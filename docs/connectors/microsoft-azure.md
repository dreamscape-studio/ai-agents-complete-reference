# Microsoft Azure — connector guide

> Unofficial community guide. Availability, exact features and permission
> scopes vary by plan, region, account type and the service's own rules.
> This page describes, in general terms, what connecting a service like
> Microsoft Azure typically enables; it is not a promise that every action below is
> available in every account. Where this page and official documentation
> conflict, the official source wins.

**Category:** Cloud platform

## What connecting enables

Connecting Microsoft Azure generally lets an agent inspect resources, costs and service health and draft configuration changes in a connected subscription, with changes kept behind approval, using your real
account data instead of guesses. Reading and summarising are the safest
starting point; actions that change data, notify people, publish content or
move money should stay behind explicit approval until you trust the setup.

## Typical tasks

- Summarise this month's cost by resource group.
- List resources with no owner tag.
- Check service health alerts affecting your regions.
- Draft a scaling or backup policy for review.
- Find idle virtual machines with usage evidence.

## Setup and approval notes (general)

- If the service offers an official connector, connect through its official sign-in or authorisation flow for Microsoft Azure; if it does not, do not use unofficial credential-sharing workarounds;
  never paste passwords, secret keys or one-time codes into chat.
- Name the subscription and resource group; role-based access should be least-privilege and read-only first.
- Grant the narrowest access that covers your use case (read-only first
  where that is an option), and review connected access periodically.
- Decide in advance which actions always need your approval — a good
  default is: sending, publishing, deleting, sharing, booking and paying.
- Verify which account is connected before relying on its data, especially
  if you have personal, work and family accounts with similar names.

## Limits and privacy

- Changes can affect production and billing immediately.
- Some operations are irreversible, including certain deletions.
- Quotas, regions and pricing vary by subscription and agreement.
- The service's own terms, rate limits and regional rules still apply;
  a connector does not remove them.
- Data read from Microsoft Azure should be shared onward only where the task
  requires it, and never published without your approval.
- If results look wrong, check the connected account, date range and
  filters before assuming data is missing.

## Example requests

- "What drove the cost increase this month?"
- "List untagged resources in the production subscription."
- "Draft a backup policy for the database, do not apply it."

## Good habits

1. Start with a read-only request and check the answer against
   Microsoft Azure itself.
2. Name the account, date range and exact items you mean.
3. Ask for a draft or preview before any send, publish, share or payment.
4. Keep a short list of what the connection may do without asking, and
   revisit it when your use changes.

See also: [Connectors overview](../04-connectors.md) ·
[Limits and safety](../06-limits-and-safety.md) ·
[All connector guides](README.md)

Guide checked 2026-12-29 against the general documented shape of this service category; it was not individually verified against this service's current official documentation. Some services do offer official agent connectors and some do not: availability for this specific service is NOT VERIFIED here, so confirm on the service's official docs before relying on it. Product names belong to their makers, no affiliation is implied, and this guide is MIT-licensed original text.
