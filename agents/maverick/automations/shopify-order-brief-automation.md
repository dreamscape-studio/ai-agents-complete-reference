# Automating Shopify order brief with a silence rule (Maverick)

[Maverick overview](../README.md) | [All Maverick automations](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when Shopify order brief should happen on a trigger without you remembering, but only while a silence rule stops it becoming noise.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a reported Shopify integration
- Deliverable: orders and fulfilment exceptions summarised by text
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: order numbers quoted, no money moved without a separate prompt

## Steps

1. Write the trigger in one sentence: what event in a reported Shopify integration starts Shopify order brief, and what must never trigger it.
2. Define the output as orders and fulfilment exceptions summarised by text, plus a silence rule: no message when nothing changed.
3. Add a stop condition and an expiry or review date before switching it on.
4. Observe one full cycle including a no-news period; verify order numbers quoted, no money moved without a separate prompt.
5. If it fires wrongly or risks refunding or cancelling an order from a summary alone, pause it first and diagnose second.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For Shopify order brief specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is refunding or cancelling an order from a summary alone. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Order numbers quoted, no money moved without a separate prompt.
- The deliverable itself (orders and fulfilment exceptions summarised by text) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- Voice calling, phone calls on your behalf and a native iOS/Android app are NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
