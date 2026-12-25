# Security audit: contact confirmation call (Martin)

[Martin overview](../README.md) | [All Martin security audits](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Martin or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use on a schedule, and after any incident, to audit who and what can reach iOS-synced contacts and the meeting details through contact confirmation call, because the named risk is the contact agreeing to something different from what was reported.

Grounding: Martin is a single-user executive-assistant style agent reachable by phone call, SMS, WhatsApp, email, Slack, iOS app and web, with Gmail/Outlook inbox work, multi-account calendar work, to-dos, reminders, notes, research, contact texting/calling after phone-number connection and iOS contact sync, image analysis and PDF/TXT/CSV parsing; Pro adds wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts/triage. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: iOS-synced contacts and the meeting details
- Deliverable: a call to a contact confirming a meeting, with a written outcome note
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: outcome note quoting time, place and who confirmed

## Steps

1. List every account, person and automation that can reach iOS-synced contacts and the meeting details, including ones you connected and forgot.
2. Check scopes: read versus write, send versus draft, share versus view; narrow anything wider than the job.
3. Test the dangerous path safely: confirm the system stops before the contact agreeing to something different from what was reported.
4. Verify the audit evidence: outcome note quoting time, place and who confirmed, plus a dated access list kept outside the product.
5. Revoke stale access at the provider, rotate any shared secret, and set the next audit date.

## Approval gate

Stop and get an explicit human yes before Martin sends mail, texts or calls a contact, books or moves a calendar event, or applies labels/folders in bulk. For contact confirmation call specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is the contact agreeing to something different from what was reported. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Outcome note quoting time, place and who confirmed.
- The deliverable itself (a call to a contact confirming a meeting, with a written outcome note) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- No free plan, and Basic is limited to 2 tasks at a time with limited proactive actions.
- Contact texting/calling requires phone-number connection and iOS contact sync; no Android app was found.
- Telegram scope beyond the app 1.5.100 release note is NOT VERIFIED
- Pricing context: Basic $21/month billed yearly or $35 monthly (basic models, limited proactive actions, 2 tasks at a time); Pro $30 yearly-billed or $49 monthly (most advanced models, unlimited proactive actions and custom tasks); 7-day trial, no permanent free plan (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Martin overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
