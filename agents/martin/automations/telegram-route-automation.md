# Automating Telegram route with a silence rule (Martin)

[Martin overview](../README.md) | [All Martin automations](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Martin or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when Telegram route should happen on a trigger without you remembering, but only while a silence rule stops it becoming noise.

Grounding: Martin is a single-user executive-assistant style agent reachable by phone call, SMS, WhatsApp, email, Slack, iOS app and web, with Gmail/Outlook inbox work, multi-account calendar work, to-dos, reminders, notes, research, contact texting/calling after phone-number connection and iOS contact sync, image analysis and PDF/TXT/CSV parsing; Pro adds wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts/triage. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: the Telegram integration noted in app version 1.5.100
- Deliverable: tasks sent to Martin over Telegram instead of the app
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: one low-stakes task completed end to end on Telegram first

## Steps

1. Write the trigger in one sentence: what event in the Telegram integration noted in app version 1.5.100 starts Telegram route, and what must never trigger it.
2. Define the output as tasks sent to Martin over Telegram instead of the app, plus a silence rule: no message when nothing changed.
3. Add a stop condition and an expiry or review date before switching it on.
4. Observe one full cycle including a no-news period; verify one low-stakes task completed end to end on Telegram first.
5. If it fires wrongly or risks assuming Telegram parity with the app when scope is unconfirmed, pause it first and diagnose second.

## Approval gate

Stop and get an explicit human yes before Martin sends mail, texts or calls a contact, books or moves a calendar event, or applies labels/folders in bulk. For Telegram route specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is assuming Telegram parity with the app when scope is unconfirmed. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- One low-stakes task completed end to end on Telegram first.
- The deliverable itself (tasks sent to Martin over Telegram instead of the app) is visible and matches the approved proposal.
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
