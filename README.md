# koolhippo.com

Website for KoolHippo LLC (Alabama). Plain static HTML + CSS, no build step needed to deploy.

- Pages: Home, About, Apps, Contact, Privacy Policy, Terms of Use, 404.
- To regenerate the pages after editing text: `python3 tools/build.py . && cp tools/style.css .`
- Hosting: GitHub Pages (main branch, root) with custom domain koolhippo.com (CNAME file). DNS stays at GoDaddy; only the website records (`@` A records to 185.199.108-111.153, `www` CNAME to cybergorisrepo-cmyk.github.io) point at GitHub. Never change MX/TXT/DKIM records: they carry email.

© 2026 KoolHippo LLC. All rights reserved.
