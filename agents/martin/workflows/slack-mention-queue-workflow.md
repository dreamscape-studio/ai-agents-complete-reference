# Slack mention queue workflow with Martin

[Martin overview](../README.md) | [All Martin workflows](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Martin or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when Slack mention queue recurs often enough to deserve a fixed sequence instead of a fresh improvisation each time, and the output you need is mentions across workspaces ranked by whether they need a reply.

Grounding: Martin is a single-user executive-assistant style agent reachable by phone call, SMS, WhatsApp, email, Slack, iOS app and web, with Gmail/Outlook inbox work, multi-account calendar work, to-dos, reminders, notes, research, contact texting/calling after phone-number connection and iOS contact sync, image analysis and PDF/TXT/CSV parsing; Pro adds wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts/triage. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: connected Slack workspaces (up to five reported)
- Deliverable: mentions across workspaces ranked by whether they need a reply
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: workspace and channel named beside each mention

## Steps

1. Freeze the inputs: name connected Slack workspaces (up to five reported), the date window with time zone, and who may be contacted or changed.
2. Ask Martin for mentions across workspaces ranked by whether they need a reply as a proposal first, with unknowns marked rather than guessed.
3. Check the proposal against the source yourself: workspace and channel named beside each mention.
4. Approve only the exact action shown; anything beyond it returns for a new approval, because the failure to prevent is answering in the wrong workspace or channel.
5. File the confirmation outside the chat and note one rule to tighten for next time.

## Approval gate

Stop and get an explicit human yes before Martin sends mail, texts or calls a contact, books or moves a calendar event, or applies labels/folders in bulk. For Slack mention queue specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is answering in the wrong workspace or channel. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Workspace and channel named beside each mention.
- The deliverable itself (mentions across workspaces ranked by whether they need a reply) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Contact texting/calling requires phone-number connection and iOS contact sync; no Android app was found.
- Key background features (wake-up calls, digest, Cc-to-schedule, proactive drafts) are Pro features.
- Google Drive, ClickUp and Notion were announced as coming soon; current availability is NOT VERIFIED
- Pricing context: Basic $21/month billed yearly or $35 monthly (basic models, limited proactive actions, 2 tasks at a time); Pro $30 yearly-billed or $49 monthly (most advanced models, unlimited proactive actions and custom tasks); 7-day trial, no permanent free plan (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Martin overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
