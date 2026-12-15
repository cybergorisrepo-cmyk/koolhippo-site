# Nemukaba Security

**Updated:** December 15, 2026 · **Product:** Nemukaba, offered through AWS Marketplace ·
**Publisher:** KoolHippo LLC, Alabama, USA · **Security contact:** koolhippollc@gmail.com

Nemukaba is not released yet. This page describes how it is designed, and we will update it before launch.

## Runs in your AWS account
- Nemukaba is deployed into your own AWS account. Your alarms, CloudTrail activity, deploy details and cost data are
  processed and stored there, under your own AWS security controls, and are not copied to KoolHippo LLC.
- One-click setup shows you exactly what it will create before anything happens. Nothing is created until you approve it,
  and you can remove everything at any time.

## Least privilege
- Analysis uses read-only permissions, limited to what Nemukaba needs: alarm details, CloudTrail events, deployment
  details from the GitLab projects you connect, and cost and usage data.
- Nemukaba does not change or delete your resources, and it does not read the contents of your databases, storage
  buckets or application data.
- GitLab access uses a token you create with read-only scopes for the projects you choose. You can revoke it in GitLab
  at any time.

## Data protection
- Data Nemukaba keeps is encrypted at rest and in transit using AWS encryption in your account.
- Nemukaba has no advertising, analytics or tracking code.
- Each AWS action Nemukaba takes is recorded in your own AWS CloudTrail, so your team can audit it.

## Reporting a vulnerability
Please email **koolhippollc@gmail.com** with "Nemukaba Security" in the subject line. Don't post security problems in
public. We aim to reply within a few business days and will tell you when a fix is ready. Please never send passwords,
access keys or tokens by email.

