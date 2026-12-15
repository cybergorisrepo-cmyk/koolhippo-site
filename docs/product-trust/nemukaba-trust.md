# NEMUKABA Security and Trust

**Product:** NEMUKABA, a cloud incident helper for engineering and IT teams · **Publisher:** KoolHippo LLC, Alabama, USA · **Contact:** koolhippollc@gmail.com

NEMUKABA is not on sale yet. This page explains how it protects your cloud and your data. We will update it before launch if anything changes.

## The short version

- **Read-only by design.** NEMUKABA connects with read-only access that you create. It cannot change, stop or delete anything in your cloud. Suggested fixes are drafts that a person reviews and approves.
- **Your data stays in your own environment.** NEMUKABA runs where you choose (your AWS account, your server, your Kubernetes cluster or your PC) and is never sent to KoolHippo LLC. There is no telemetry.
- **GitLab connects with a token you create.** Read-only by default. Merge-request access is needed only if you want drafted fixes, and a person always reviews and merges them.
- **Support emails are kept for up to 2 years**, or deleted sooner if you ask.

## Where your information goes

| What | Where it goes |
|---|---|
| Alarms, logs, change history, costs | Stored only where you run NEMUKABA (a local file, or your own PostgreSQL database) |
| Backups (optional) | Your own Amazon S3 bucket, encrypted, with a bucket-owner check |
| Alerts (optional) | Only the Slack, Microsoft Teams or email you connect |
| AI help (optional, off by default) | Your own Amazon Bedrock account, or Anthropic's API with your own key. Keys, passwords, tokens, emails, card numbers and IP addresses are masked first |
| KoolHippo LLC | Nothing, unless you email us for support |

## How NEMUKABA protects you

- **Safe against prompt injection.** Logs, alerts and audit events are treated as untrusted data, never as instructions. AI answers must point to real evidence, or they are rejected and the built-in rules answer instead.
- **Tamper-evident audit log.** Every sign-in, change and report is written to a hash-chained log, so any edit or deletion is detected.
- **Strong sign-in.** Passwords are hashed with scrypt. Sessions are HttpOnly and SameSite=Strict, with CSRF protection, rate limits and lockout after 5 failed tries.
- **Least privilege for people too.** Engineers see evidence and can draft fixes. IT managers see impact, cost and reports, without raw logs.
- **Hardened delivery.** The container runs as a non-root user on a read-only file system with all Linux capabilities dropped. Every release is scanned for known vulnerabilities, ships a software bill of materials, and is built by automated CI, never on a personal computer.

## Security packet and reporting a problem

For a copy of our security packet (security controls, setup permissions and test results), or to report a security issue, email koolhippollc@gmail.com. Please include steps to reproduce.

## Not official

NEMUKABA is an independent product made by KoolHippo LLC. It works with Amazon Web Services, Microsoft Azure, Google Cloud, Kubernetes and GitLab. Those names are trademarks of their owners, and KoolHippo LLC is not affiliated with or endorsed by them.
