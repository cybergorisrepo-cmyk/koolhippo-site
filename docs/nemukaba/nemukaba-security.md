# Nemukaba Security

**Updated:** December 15, 2026 · **Product:** Nemukaba, offered through AWS Marketplace ·
**Publisher:** KoolHippo LLC, Alabama, USA · **Security contact:** koolhippollc@gmail.com

Nemukaba is not released yet. This page describes how it is designed, and we will update it before launch.

## Your data stays with you
- Your data stays in your own environment and is never sent to KoolHippo. Nemukaba runs in your own AWS account, on
  your own server with Docker or Kubernetes, or on a Windows or Linux PC. There is no telemetry.
- Alerts go only where you send them: the Slack, Microsoft Teams or email destinations you set up, over HTTPS or TLS.
- One-click setup in AWS shows you what it will create before anything happens, and nothing is created until you approve it.

## Read-only by design
- Nemukaba reads AWS through an IAM role with an External ID, AWS's recommended defense against the confused-deputy
  problem. It never asks for access keys, and it only calls read APIs.
- Kubernetes access needs only get and list. Azure, Google Cloud and DigitalOcean connect with read-only roles or tokens.
- GitLab connects with a token you create. Read-only by default. Allow merge requests only if you want drafted fixes,
  and a person always approves them. Nemukaba never merges and never pushes to a protected branch.

## Secrets never reach the AI
- AI is off by default; the built-in rules engine explains alarms without it.
- If you turn AI on, keys, tokens, passwords, emails, card numbers and IP addresses are masked before anything is sent.
- Logs, alerts and audit events are treated as untrusted data, never as instructions. AI answers must cite real
  evidence, or they are rejected and the built-in rules answer instead.

## Accounts, roles and audit
- Passwords are hashed with scrypt. Sessions use HttpOnly, SameSite=Strict cookies with CSRF protection, and sign-in
  locks after 5 failed tries.
- Roles are enforced on the server: engineers see evidence and can draft fixes; IT managers see impact, cost and
  reports without raw logs; admins manage users and connections.
- Every sign-in, AI answer, fix draft and report is written to a hash-chained audit log, so any edit or deletion is detected.

## Encryption
- Optional backups go to your own S3 bucket with SSE-KMS or SSE-S3 encryption and bucket-owner checks.
- Database connections use TLS.

## Reporting a vulnerability
Please email **koolhippollc@gmail.com** with "Nemukaba Security" in the subject line. Don't post security problems in
public. We aim to reply within a few business days and will tell you when a fix is ready. Please never send passwords,
access keys or tokens by email. A security packet for buyers is available on request.
