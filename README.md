# koolhippo.com

Website for KoolHippo LLC (Alabama). Plain static HTML + CSS, no build step needed to deploy.

- Pages: Home, About, Apps, Contact, Privacy Policy, Terms of Use, 404.
- To regenerate the pages after editing text: `python3 tools/build.py . && cp tools/style.css .`
- Hosting: Netlify (Free plan), deploys from `main`. DNS stays at GoDaddy; only the website records (`@` A record to 75.2.60.5, `www` CNAME to koolhippo-site.netlify.app) point at Netlify. GitHub Pages is turned off. Never change MX/TXT/DKIM records: they carry email. See docs/HOSTING.md.

© 2026 KoolHippo LLC. All rights reserved.
