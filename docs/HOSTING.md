# Hosting notes (koolhippo.com)

This file holds no passwords, tokens, keys or personal details. Sign-ins
happen in the owner's own browser and are never stored in this repo.

## Where the site lives

| Piece | Service | Notes |
|---|---|---|
| Domain + DNS | GoDaddy | Owner signs in. Every DNS change needs an SMS code sent to the owner. |
| Email on the domain | Microsoft 365 via GoDaddy | **Never change MX, TXT (SPF/DMARC), DKIM or autodiscover records.** |
| Website hosting | Netlify, Free plan ($0) | Team "KoolHippo LLC's team". Signed in with GitHub. Deploys from `main` of this repo. |
| Backup host | GitHub Pages | Same repo (`CNAME` file). Not the active host once DNS points at Netlify. |

## How a change goes live

1. Edit `tools/build.py` / `tools/style.css`.
2. Run `python3 tools/build.py .` and `cp tools/style.css .`
3. Commit and push to `main`. Netlify publishes it within about a minute.

`netlify.toml` sets the security headers (HSTS, CSP, no framing, nosniff)
and sends `www.koolhippo.com` to `koolhippo.com`.

## DNS records the website uses (only these change)

- `@` A record -> Netlify's load balancer address (shown in Netlify under
  Domain management).
- `www` CNAME -> the site's `*.netlify.app` name.

HTTPS certificates are issued free by Netlify (Let's Encrypt) and renew
automatically.

## Security rules

- Netlify's GitHub access is limited to this one repository.
- No build step, no server code, no forms, no JavaScript on the site.
- Never commit `.env`, keys, tokens or passwords (`.gitignore` blocks the
  common ones; GitHub secret scanning is on).
- Turn on two-factor sign-in for GitHub, GoDaddy and Netlify accounts.
