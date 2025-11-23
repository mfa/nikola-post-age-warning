# -*- coding: utf-8 -*-
"""Post Age Warning Plugin for Nikola

Adds a JavaScript-powered age warning to blog posts older than a configurable
threshold. The warning is calculated client-side, staying accurate on static sites.

Configuration (add to conf.py):
    POST_AGE_WARNING_ENABLED = True  # Enable/disable (default: True)
    POST_AGE_WARNING_THRESHOLD = 1    # Age in years (default: 1)
    POST_AGE_WARNING_STYLE = {}       # Optional: custom CSS styles
"""

from nikola.plugin_categories import LateTask
from pathlib import Path
import shutil


class PostAgeWarning(LateTask):
    """Injects age warning JavaScript into posts."""

    name = "post_age_warning"

    def set_site(self, site):
        self.site = site
        return super().set_site(site)

    def gen_tasks(self):
        """Copy JS file and inject script into HTML files."""
        plugin_dir = Path(__file__).parent
        output_folder = self.site.config['OUTPUT_FOLDER']

        # Task 1: Copy JavaScript file
        js_source = plugin_dir / 'post-age-warning.js'
        js_target = Path(output_folder) / 'assets' / 'js' / 'post-age-warning.js'

        def copy_js_file():
            js_target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(js_source, js_target)

        yield {
            'basename': self.name,
            'name': f'{self.name}:copy_js',
            'targets': [str(js_target)],
            'file_dep': [str(js_source)],
            'actions': [(copy_js_file,)],
            'clean': True,
        }

        # Task 2: Inject script into posts
        if not self.site.config.get('POST_AGE_WARNING_ENABLED', True):
            return

        threshold = self.site.config.get('POST_AGE_WARNING_THRESHOLD', 1)
        style = self.site.config.get('POST_AGE_WARNING_STYLE') or {
            'background-color': '#fff3cd',
            'border': '1px solid #ffc107',
            'border-radius': '4px',
            'padding': '12px 15px',
            'margin': '20px 0',
            'color': '#856404',
            'font-size': '0.9em'
        }

        style_string = '; '.join([f"{k}: {v}" for k, v in style.items()])
        script = f"""<script>
window.POST_AGE_WARNING_CONFIG = {{
    threshold: {threshold},
    style: {repr(style_string)}
}};
</script>
<script src="/assets/js/post-age-warning.js"></script>"""

        for post in self.site.timeline:
            # Skip pages, only inject into blog posts
            if not post.use_in_feeds:
                continue
            output_name = post.destination_path()
            if not Path(output_name).is_absolute():
                output_name = Path(output_folder) / output_name
            else:
                output_name = Path(output_name)

            def is_uptodate(output_name=output_name, script=script):
                """Check if script is already injected."""
                if not output_name.exists():
                    return False
                with open(output_name, 'r', encoding='utf-8') as f:
                    return script in f.read()

            def inject_script(output_name=output_name, script=script):
                if not output_name.exists():
                    return
                with open(output_name, 'r', encoding='utf-8') as f:
                    content = f.read()
                if '</head>' in content and script not in content:
                    content = content.replace('</head>', f'{script}</head>', 1)
                    with open(output_name, 'w', encoding='utf-8') as f:
                        f.write(content)

            yield {
                'basename': self.name,
                'name': f'{self.name}:inject:{output_name}',
                'file_dep': [str(output_name)],
                'actions': [(inject_script,)],
                'uptodate': [(is_uptodate,)],
            }
