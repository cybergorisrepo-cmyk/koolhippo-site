# Nemukaba Privacy Policy

**Effective:** December 15, 2026 · **Product:** Nemukaba, offered through AWS Marketplace ·
**Publisher:** KoolHippo LLC, Alabama, USA · **Contact:** koolhippollc@gmail.com

Nemukaba is not released yet. We will update this policy and its date before launch if anything below changes.

## The short version
- **Your data stays in your own environment and is never sent to KoolHippo.** Nemukaba runs where you install it: your
  own AWS account, your own server (Docker or Kubernetes), or a Windows or Linux PC.
- **Alerts go only where you send them.** Nemukaba sends nothing anywhere unless you set it up, and it masks secrets and
  personal data first.
- **No ads, no trackers, no telemetry.** Nemukaba and koolhippo.com have no advertising, analytics or tracking code.
- **We never sell your data,** never use it for advertising, and never share it with data brokers.

## What Nemukaba reads in your environment
| What | Why |
|---|---|
| Alarms and alerts: Amazon CloudWatch, plus tools you connect such as Prometheus Alertmanager, Grafana, Datadog, Azure Monitor and Google Cloud Monitoring | To know which alarm to explain |
| Change and activity records: AWS CloudTrail, and in preview Azure Activity Log, Google Cloud Audit Logs and DigitalOcean account actions | To show who changed what, and to spot risky or suspicious changes |
| Logs and Kubernetes events and rollouts around the alarm time | To find errors and bad rollouts |
| Deploys and merge requests from the GitLab projects you connect | To show which deploys happened before the alarm |
| Cost and usage data and resource usage metrics | To show spending, spikes and ways to save |

Nemukaba reads your cloud with read-only access and does not change, stop or delete anything. It does not read the
contents of your databases, storage buckets or application data.

## What Nemukaba keeps
Incident cards, the evidence behind them, past incidents (so it can learn from your history), the user names, hashed
passwords and roles of the people you add, and a tamper-evident audit log. All of it is stored where you choose: a file
on your PC or server, or your own PostgreSQL database, plus optional encrypted backups to your own Amazon S3 bucket.
You decide how long to keep it, and uninstalling Nemukaba and deleting its storage removes it.

## When data leaves your environment
Only when you turn on a feature that needs it, and only to the place you choose:
- **Alerts** to the Slack, Microsoft Teams or email addresses you set up. Text is masked first.
- **Optional AI explanations,** off by default. If you turn them on, masked evidence is sent to Claude on Amazon Bedrock
  in your AWS account or to the Anthropic API under your own account, and that provider's terms apply.
- **Draft fixes** create a merge request in your own GitLab, only when a person clicks "Draft fix".
- **Backups** go to your own S3 bucket.

None of these send data to KoolHippo LLC.

## What KoolHippo LLC receives
- **Subscription details from AWS Marketplace,** which AWS shares with every seller: your AWS account ID, the product and
  plan you chose, and usage for billing. AWS handles payment; we never see card details.
- **Support emails.** If you contact us, we keep your name, email address and message for up to two years after your
  last message, or delete them sooner if you ask. Please don't send us logs with secrets, access keys or tokens.

## How we use it
Only to provide Nemukaba, bill through AWS Marketplace, and answer support requests. We don't use your data to train
AI models.

## Sharing
We share the small amount of data we hold only with AWS for Marketplace billing, with the provider of our email service,
or when the law requires it. If KoolHippo LLC is ever sold or merged, this policy still applies to that data.

## Your choices and rights
You can ask to see, correct, export or delete the data we hold by emailing koolhippollc@gmail.com. Depending on where you
live (for example the EU, the UK or California), you may have more rights under local law; we honor them.

## Children
Nemukaba is a business tool for engineering and IT teams and is not meant for children.

## Changes
If we change this policy, we will update the date above and, for big changes, tell subscribers by email before they apply.

## Contact
KoolHippo LLC, Alabama, USA · koolhippollc@gmail.com
