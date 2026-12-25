# Failure mode: bulk-looking edits applied to the wrong account record (Maverick)

[Maverick overview](../README.md) | [All Maverick failure modes](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when this has happened or nearly happened: bulk-looking edits applied to the wrong account record. It is a recovery and prevention guide, not a blame exercise.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a reported Salesforce integration
- Deliverable: a record field change shown field by field before applying
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: record ID and field diff in the approval prompt

## Steps

1. Stop the spread first: pause Salesforce record change and prevent a second occurrence of bulk-looking edits applied to the wrong account record.
2. Reconstruct what happened from a reported Salesforce integration and the confirmation trail, separating fact from recollection.
3. Reverse what can be reversed (recall, correct, rebook, refund) and tell affected people plainly what changed.
4. Verify recovery with evidence: record ID and field diff in the approval prompt.
5. Change exactly one rule, scope or approval step so the same failure cannot repeat silently, and log it.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For Salesforce record change specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is bulk-looking edits applied to the wrong account record. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Record ID and field diff in the approval prompt.
- The deliverable itself (a record field change shown field by field before applying) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- The exact integration catalogue and whether 'hundreds' counts actions rather than apps is NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
