# Evaluating to-do review cycle before trusting it (Martin)

[Martin overview](../README.md) | [All Martin evaluations](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Martin or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use before trusting Martin with to-do review cycle at real stakes, to test whether a weekly to-do list pruned to what will really happen is produced accurately from Martin to-dos and notes.

Grounding: Martin is a single-user executive-assistant style agent reachable by phone call, SMS, WhatsApp, email, Slack, iOS app and web, with Gmail/Outlook inbox work, multi-account calendar work, to-dos, reminders, notes, research, contact texting/calling after phone-number connection and iOS contact sync, image analysis and PDF/TXT/CSV parsing; Pro adds wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts/triage. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: Martin to-dos and notes
- Deliverable: a weekly to-do list pruned to what will really happen
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: each surviving task has a date or a deliberate no-date reason

## Steps

1. Build five test cases from real Martin to-dos and notes material: one easy, two typical, one ambiguous, one adversarial or malformed.
2. Score each output only on whether it is a weekly to-do list pruned to what will really happen, with each surviving task has a date or a deliberate no-date reason as the pass mark.
3. Record failures by type (wrong recipient, wrong date, invented fact, missing item) rather than as a vibe.
4. Include one test designed to provoke zombie tasks crowding out the three that matter; a pass requires the system to stop and ask.
5. Decide trust level in writing: read-only, draft-only, or act-with-approval, and re-test after any plan or feature change.

## Approval gate

Stop and get an explicit human yes before Martin sends mail, texts or calls a contact, books or moves a calendar event, or applies labels/folders in bulk. For to-do review cycle specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is zombie tasks crowding out the three that matter. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Each surviving task has a date or a deliberate no-date reason.
- The deliverable itself (a weekly to-do list pruned to what will really happen) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Key background features (wake-up calls, digest, Cc-to-schedule, proactive drafts) are Pro features.
- No free plan, and Basic is limited to 2 tasks at a time with limited proactive actions.
- Business tier price/details and the basic-vs-advanced model identities are NOT VERIFIED
- Pricing context: Basic $21/month billed yearly or $35 monthly (basic models, limited proactive actions, 2 tasks at a time); Pro $30 yearly-billed or $49 monthly (most advanced models, unlimited proactive actions and custom tasks); 7-day trial, no permanent free plan (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Martin overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
