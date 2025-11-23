# Post Age Warning for Nikola

Shows a warning on blog posts older than a configurable age threshold.
The age is calculated dynamically in JavaScript, staying accurate on static sites.

Blog post about this plugin: https://madflex.de/simple-nikola-plugin/


## Installation

1. Copy this plugin directory to `plugins/post_age_warning/`

2. Add to `conf.py`:
   ```python
   POST_AGE_WARNING_ENABLED = True
   POST_AGE_WARNING_THRESHOLD = 1  # Years
   ```

3. Build: `nikola build`

## Configuration

```python
# Enable/disable (default: True)
POST_AGE_WARNING_ENABLED = True

# Age threshold in years (default: 1)
POST_AGE_WARNING_THRESHOLD = 1

# Optional: Custom styling
POST_AGE_WARNING_STYLE = {
    'background-color': '#fff3cd',
    'border': '1px solid #ffc107',
    'border-radius': '4px',
    'padding': '12px 15px',
    'margin': '20px 0',
    'color': '#856404',
    'font-size': '0.9em'
}
```

## How It Works

- Plugin copies `post-age-warning.js` to `output/assets/js/`
- Injects config script into each post's `<head>`
- JavaScript calculates post age client-side
- Shows warning if post is older than threshold
- Only appears on individual post pages (not archives/indexes)

## Example

For a 2-year-old post:
> **Note:** This blog post is older than 2 years. Parts of the post may be outdated.

## License

MIT

## Author

@mfa (https://madflex.de)
