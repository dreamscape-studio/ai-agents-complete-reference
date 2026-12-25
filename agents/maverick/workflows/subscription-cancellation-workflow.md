# Subscription cancellation workflow with Maverick

[Maverick overview](../README.md) | [All Maverick workflows](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when subscription cancellation recurs often enough to deserve a fixed sequence instead of a fresh improvisation each time, and the output you need is one subscription cancelled with amount, renewal date and confirmation.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a subscription list Maverick compiled
- Deliverable: one subscription cancelled with amount, renewal date and confirmation
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: provider confirmation, not only Maverick's message

## Steps

1. Freeze the inputs: name a subscription list Maverick compiled, the date window with time zone, and who may be contacted or changed.
2. Ask Maverick for one subscription cancelled with amount, renewal date and confirmation as a proposal first, with unknowns marked rather than guessed.
3. Check the proposal against the source yourself: provider confirmation, not only Maverick's message.
4. Approve only the exact action shown; anything beyond it returns for a new approval, because the failure to prevent is cancelling the wrong plan or losing access you still need.
5. File the confirmation outside the chat and note one rule to tighten for next time.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For subscription cancellation specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is cancelling the wrong plan or losing access you still need. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Provider confirmation, not only Maverick's message.
- The deliverable itself (one subscription cancelled with amount, renewal date and confirmation) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- WhatsApp and SMS channels are NOT VERIFIED; the official messages page lists iMessage and Telegram
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
