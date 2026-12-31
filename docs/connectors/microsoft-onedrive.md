# Microsoft OneDrive — connector guide

> Unofficial community guide. Availability, exact features and permission
> scopes vary by plan, region, account type and the service's own rules.
> This page describes, in general terms, what connecting a service like
> Microsoft OneDrive typically enables; it is not a promise that every action below is
> available in every account. Where this page and official documentation
> conflict, the official source wins.

**Category:** Cloud storage

## What connecting enables

Connecting Microsoft OneDrive generally lets an agent find, read, upload and share files in OneDrive, using your real
account data instead of guesses. Reading and summarising are the safest
starting point; actions that change data, notify people, publish content or
move money should stay behind explicit approval until you trust the setup.

## Typical tasks

- Locate project files.
- Share a view-only link.
- Organise a messy folder tree.
- Summarise documents in a folder.

## Setup and approval notes (general)

- If the service offers an official connector, connect through its official sign-in or authorisation flow for Microsoft OneDrive; if it does not, do not use unofficial credential-sharing workarounds;
  never paste passwords, secret keys or one-time codes into chat.
- Prefer named-person sharing over anyone-with-the-link sharing.
- Grant the narrowest access that covers your use case (read-only first
  where that is an option), and review connected access periodically.
- Decide in advance which actions always need your approval — a good
  default is: sending, publishing, deleting, sharing, booking and paying.
- Verify which account is connected before relying on its data, especially
  if you have personal, work and family accounts with similar names.

## Limits and privacy

- Sharing links can be forwarded.
- Sync conflicts create duplicate versions.
- Quota and file-size limits apply.
- The service's own terms, rate limits and regional rules still apply;
  a connector does not remove them.
- Data read from Microsoft OneDrive should be shared onward only where the task
  requires it, and never published without your approval.
- If results look wrong, check the connected account, date range and
  filters before assuming data is missing.

## Example requests

- "Find the latest budget file and who it is shared with."
- "Upload this PDF to Reports and share it with the team."
- "List files not modified in a year."

## Good habits

1. Start with a read-only request and check the answer against Microsoft OneDrive
   itself.
2. Name the account, date range and exact items you mean.
3. Ask for a draft or preview before any send, publish, share or payment.
4. Keep a short list of what the connection may do without asking, and
   revisit it when your use changes.

See also: [Connectors overview](../04-connectors.md) ·
[Limits and safety](../06-limits-and-safety.md) ·
[All connector guides](README.md)

Guide checked 2026-12-29 against the general documented shape of this service category; it was not individually verified against this service's current official documentation. Some services do offer official agent connectors and some do not: availability for this specific service is NOT VERIFIED here, so confirm on the service's official docs before relying on it. Product names belong to their makers, no affiliation is implied, and this guide is MIT-licensed original text.
