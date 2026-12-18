# Nemukaba Privacy Policy

**Last updated:** 2026-12-18 · **Publisher:** KoolHippo LLC, Alabama, USA · support@koolhippo.com

Nemukaba is not released yet. We will update this policy and its date before launch if anything changes.

## The short version
- NEMUKABA runs in **your own environment** (your AWS, Azure or Google Cloud account, your server, or your PC).
  Your data stays there and is **never sent to KoolHippo LLC**. There is no telemetry, no analytics and no ads.
- Alerts go **only** to the Slack, Microsoft Teams or email you connect.
- Optional AI is **off by default**. When on, it runs through **Amazon Bedrock in your own AWS account**. If you choose
  Anthropic's API instead, only a **masked** incident summary is sent there (keys, tokens, passwords, emails, card
  numbers, account-like numbers and IP addresses are removed first).
- GitLab connects with a token **you create**. It is read-only by default; you can allow draft merge requests, and a
  person always reviews and merges them.
- We never sell data, never use it for advertising and never use it to train AI.

## 1. What NEMUKABA stores, and where
| Data | Why | Where | Kept |
|---|---|---|---|
| Incident cards: alarm, evidence (deploys, config changes, log lines), causes, feedback | Explain incidents, learn from history | Your database: SQLite on the machine, or your PostgreSQL (for example Amazon RDS/Aurora) | Until you delete them (Settings > data retention) |
| Daily cost totals per service and per tag value you pick (for example team), resource inventory, savings history, budget | Cost tracking, forecasts, alerts and savings | Same database | Until you delete them (cost history is not shortened by incident retention) |
| User accounts: username, role, scrypt password hash, session hashes | Sign-in and permissions | Same database | Until an admin removes the user |
| Audit log: who did what and when | Tamper-evident record | `audit.jsonl` next to the database | Until you delete it |
| App log (errors, no secrets) | Troubleshooting | `logs/` in the data folder, rotated (about 8 MB max) | Rotated automatically |
| Backups you start | Recovery | A file on the machine, or **your** S3 bucket (encrypted) | You decide |

## 2. Services you connect
NEMUKABA reads from (and only from) the services you connect with credentials you create: AWS, Azure, Google Cloud,
DigitalOcean, Kubernetes, GitLab. It sends to the services you turn on: Slack, Microsoft Teams, your email server,
Amazon Bedrock or Anthropic. Each of those handles data under your agreement with it.

## 3. Support email and free trial requests
If you email support@koolhippo.com, we use your message only to help you and improve NEMUKABA. We keep support emails
for **up to 2 years**, or delete them sooner if you ask. Please do not send secrets or raw logs; if you must share a log,
remove secrets first.

When you ask for a free trial key at [koolhippo.com/nemukaba/trial](/nemukaba/trial), we receive your work email, company
name and trial code. The trial code is a scrambled form of your cloud ID; your account number is not sent. We use these
only to give each cloud one free trial, to email you your key and to answer you. We never sell them or use them for
ads. You can ask us to delete your email and company name at any time; we keep the scrambled code so the same cloud
does not get a second trial.

If you buy a license on koolhippo.com, our reseller **Paddle.com** (the Merchant of Record) processes your order,
payment, taxes and refunds under its own privacy notice. We receive your name, email, company, country and order
details, never your full card details, and use them only to deliver your license key, send invoices, handle refunds
and answer you. We keep order records as long as tax law requires.

## 3a. Reviews
If you write a review at [koolhippo.com/nemukaba/reviews](/nemukaba/reviews), we show your review, rating, role,
company size and the name you chose (or "Anonymous"). The email you may add is never shown; we use it only to check you
are a real user. Ask us any time to remove your review.

## 4. Your rights
You control all data in your environment and can export or delete it any time (Settings > Back up, or the database
itself). For the support emails and trial requests we hold, you can ask us to see, correct or delete them; we answer within 45 days. This
applies wherever you are, including under the Alabama Personal Data Protection Act (from May 1, 2027), other US state
laws and the EU/UK GDPR.

## 5. Children
NEMUKABA is business software and is not meant for children under 13.

## 6. Security and breaches
See the [Nemukaba Security page](/nemukaba/security). If we ever learn of a breach affecting personal information we hold (support emails and trial requests), we will tell you
and the authorities as the law requires (for Alabama, within 45 days).

## 7. Changes
We will update the date above and note changes in the release notes. Contact: support@koolhippo.com
