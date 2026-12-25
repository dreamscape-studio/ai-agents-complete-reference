# Example: Salesforce record change, checked by hand (Maverick)

[Maverick overview](../README.md) | [All Maverick examples](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use this illustrative example to see Salesforce record change done well, including the human check that mattered; names and dates are invented.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a reported Salesforce integration
- Deliverable: a record field change shown field by field before applying
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: record ID and field diff in the approval prompt

## Steps

1. The request named the outcome (a record field change shown field by field before applying), the source (a reported Salesforce integration), a deadline with time zone, and a budget or approval ceiling.
2. The proposal came back with unknowns marked; the human checked record ID and field diff in the approval prompt before approving anything.
3. The one thing that nearly went wrong was bulk-looking edits applied to the wrong account record; it was caught at the approval step, not after the send.
4. Approval covered the exact action shown and nothing wider.
5. The confirmation was filed outside the chat, and one standing rule was tightened for next time.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For Salesforce record change specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is bulk-looking edits applied to the wrong account record. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Record ID and field diff in the approval prompt.
- The deliverable itself (a record field change shown field by field before applying) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- Voice calling, phone calls on your behalf and a native iOS/Android app are NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
