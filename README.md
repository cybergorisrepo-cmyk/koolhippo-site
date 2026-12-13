# koolhippo.com

Website for KoolHippo LLC (Alabama). Plain static HTML + CSS, no build step needed to deploy.

- Pages: Home, About, Apps, Open source, Contact, Privacy Policy, Terms of Use, 404, one page per public app, and per-app legal pages for the Android apps.
- Android app legal pages: edit `docs/app-legal/<app>-privacy.md` / `<app>-terms.md` (copied from each app's own repo), rebuild, and they are served at `/<app>/privacy` and `/<app>/terms` (rewrites in netlify.toml). Those are the addresses the apps and their Google Play listings link to.
- Icons and logos: v3 KoolHippo family pack (`img/apps/<app>-v3-256/512.webp`). When an image changes, give it a new file name (images are cached for a week).
- To regenerate the pages after editing text: `python3 tools/build.py . && cp tools/style.css .`
- Hosting: Netlify (Free plan), deploys from `main`. DNS stays at GoDaddy; only the website records (`@` A record to 75.2.60.5, `www` CNAME to koolhippo-site.netlify.app) point at Netlify. GitHub Pages is turned off. Never change MX/TXT/DKIM records: they carry email. See docs/HOSTING.md.

© 2026 KoolHippo LLC. All rights reserved.
