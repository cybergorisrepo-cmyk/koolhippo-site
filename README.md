# koolhippo.com

Website for KoolHippo LLC (Alabama). Plain static HTML + CSS, no build step needed to deploy.

- Pages: Home, About, Apps, Contact, Privacy Policy, Terms of Use, 404.
- To regenerate the pages after editing text: `python3 tools/build.py . && cp tools/style.css .`
- Hosting: Netlify (free), publish directory `/` (repo root). DNS stays at GoDaddy; only the website records (`@` and `www`) point at Netlify. Never change MX/autodiscover/TXT records: they carry the Microsoft 365 email.

© 2026 KoolHippo LLC. All rights reserved.
