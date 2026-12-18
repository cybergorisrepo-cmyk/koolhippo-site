# koolhippo.com

Website for KoolHippo LLC (Alabama). Plain static HTML + CSS, no build step needed to deploy.

- Pages: Home, About, Apps, Open source, Contact, Privacy Policy, Terms of Use, 404, one page per public app, and per-app legal pages for the Android apps.
- Android app legal pages: edit `docs/app-legal/<app>-privacy.md` / `<app>-terms.md` (copied from each app's own repo), rebuild, and they are served at `/<app>/privacy` and `/<app>/terms` (rewrites in netlify.toml). Those are the addresses the apps and their Google Play listings link to.
- Icons and logos: v3 KoolHippo family pack (`img/apps/<app>-v3-256/512.png`). Images are PNG (transparent) or JPEG only, never WebP/AVIF: some locked-down office and government PCs cannot show newer formats. When an image changes, give it a new file name (images are cached for a week).
- To regenerate the pages after editing text: `python3 tools/build.py . && cp tools/style.css .`
- Hosting: Netlify (Free plan), deploys from `main`. DNS stays at GoDaddy; only the website records (`@` A record to 75.2.60.5, `www` CNAME to koolhippo-site.netlify.app) point at Netlify. GitHub Pages is turned off. Never change MX/TXT/DKIM records: they carry email. See docs/HOSTING.md.

© 2026 KoolHippo LLC. All rights reserved.

## Every device (read before changing the site)
"Update the website" means every screen: iPhones and Android phones, tablets, Windows/Mac/Linux laptops and desktops,
big office monitors, ultrawides, 4K/5K TVs, including locked-down office and government PCs.
- Images: PNG (transparent) or JPEG only. No WebP/AVIF: Edge IE mode, security sandboxes and some web filters on
  office/government PCs cannot show them, and a `<picture>` fallback does not help when the browser picks the new format and fails.
- Never hide content behind an animation: no opacity fade-ins (a scroll fade that never finished left icons see-through
  on ultrawide monitors), no `content-visibility`. Motion is decoration only.
- Phones get readable close-ups of desktop screenshots, not shrunk desktop screens.
- Never style a link by its address (`a[href="/about.html"]`): the live site's links read `/about`, not `/about.html`
  (Netlify pretty URLs), so the rule works in testing and silently fails live. Use a class (`.nav-about`). The device
  check rewrites links the same way and fails when the top menu is cut off.
- Tables stack into one card per row on phones (column name above each answer); no sideways swiping.
- Sizes in `sizes=` / `max-width` must work when the base font grows on big screens (use vw, cap in px).
- Before merging: `python3 -m http.server 8811 &` then `python3 tools/device_check.py http://127.0.0.1:8811 chromium`.
  GitHub runs it in Chrome/Edge, Firefox and Safari engines on every pull request ("Every device check").
