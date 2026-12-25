# Example: scheduled task design, checked by hand (Maverick)

[Maverick overview](../README.md) | [All Maverick examples](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use this illustrative example to see scheduled task design done well, including the human check that mattered; names and dates are invented.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: Pro-reported scheduled tasks
- Deliverable: a recurring task with trigger, silence rule and stop condition
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: one full cycle observed, including a no-news day

## Steps

1. The request named the outcome (a recurring task with trigger, silence rule and stop condition), the source (Pro-reported scheduled tasks), a deadline with time zone, and a budget or approval ceiling.
2. The proposal came back with unknowns marked; the human checked one full cycle observed, including a no-news day before approving anything.
3. The one thing that nearly went wrong was a scheduled task messaging you daily about nothing; it was caught at the approval step, not after the send.
4. Approval covered the exact action shown and nothing wider.
5. The confirmation was filed outside the chat, and one standing rule was tightened for next time.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For scheduled task design specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is a scheduled task messaging you daily about nothing. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- One full cycle observed, including a no-news day.
- The deliverable itself (a recurring task with trigger, silence rule and stop condition) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- Voice calling, phone calls on your behalf and a native iOS/Android app are NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
