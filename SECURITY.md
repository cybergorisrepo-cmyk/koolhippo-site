# Security Policy

This repository holds the static website for KoolHippo LLC (koolhippo.com).
It has no server code, no forms, no cookies, no third-party scripts and no secrets.

## Reporting a vulnerability

Please email **koolhippollc@gmail.com** with "Security" in the subject line.
Do not open a public issue for security problems. We aim to reply within a few business days.

## Rules for contributors

- Never commit passwords, API keys, tokens, phone numbers or home addresses.
- Keep the site static: no third-party scripts, trackers or embeds.
- Every page keeps the Content-Security-Policy meta tag added by `tools/build.py`.
- Security headers live in `netlify.toml` (CSP, HSTS, frame blocking, and so on). Keep them when editing it.
- `/.well-known/security.txt` lists the security contact. Update its `Expires` date before 2027-12-13.
