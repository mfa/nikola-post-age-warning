/**
 * Post Age Warning for Nikola
 * Displays a warning on old blog posts
 */
(function() {
    'use strict';

    // Wait for DOM to be ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', checkPostAge);
    } else {
        checkPostAge();
    }

    function checkPostAge() {
        var config = window.POST_AGE_WARNING_CONFIG || {};
        var THRESHOLD_YEARS = config.threshold || 1;
        var STYLE = config.style || 'background-color: #fff3cd; border: 1px solid #ffc107; border-radius: 4px; padding: 12px 15px; margin: 20px 0; color: #856404; font-size: 0.9em;';

        var postDateElement = document.querySelector(
            'time[datetime], .postdate time, .post-date time, article time[datetime], .metadata time, header time[datetime]'
        );

        if (!postDateElement) return;

        var postDateStr = postDateElement.getAttribute('datetime');
        if (!postDateStr) {
            postDateStr = postDateElement.textContent.trim();
        }

        var postDate = new Date(postDateStr);
        var now = new Date();
        var ageMs = now - postDate;
        var ageYears = ageMs / (1000 * 60 * 60 * 24 * 365.25);

        if (ageYears < THRESHOLD_YEARS || isNaN(ageYears)) return;

        var years = Math.floor(ageYears);
        var months = Math.floor((ageYears - years) * 12);

        var ageString = '';
        if (years > 0) {
            ageString += years + ' year' + (years !== 1 ? 's' : '');
        }
        if (months > 0) {
            if (years > 0) ageString += ' and ';
            ageString += months + ' month' + (months !== 1 ? 's' : '');
        }

        var message = '<strong>Note:</strong> This blog post is older than ' + ageString + '. Parts of the post may be outdated.';

        var warning = document.createElement('div');
        warning.className = 'post-age-warning';
        warning.setAttribute('role', 'alert');
        warning.setAttribute('aria-live', 'polite');
        warning.style.cssText = STYLE;
        warning.innerHTML = message;

        var postContent = document.querySelector('.e-content, article .entry-content, .post-content, article .postbody, article > div, article');

        if (postContent) {
            postContent.insertBefore(warning, postContent.firstChild);
        }
    }
})();
