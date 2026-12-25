# Troubleshooting: group gift coordination went wrong (Maverick)

[Maverick overview](../README.md) | [All Maverick troubleshooting](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when group gift coordination produced the wrong result, nothing at all, or a result you cannot verify, and you need a group gift shortlist with a per-person ceiling and one buyer anyway.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a group chat plus approval before paying
- Deliverable: a group gift shortlist with a per-person ceiling and one buyer
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: ceiling, buyer and split confirmed in the thread before purchase

## Steps

1. Reproduce small: one item from a group chat plus approval before paying, read-only, and compare the result with a group gift shortlist with a per-person ceiling and one buyer.
2. Separate the fault: wrong source, wrong scope, stale sync, plan limit, ambiguous instruction, or product error.
3. Check the usual culprit first: one person paying before the group agreed the amount.
4. Fix one variable, retest, and verify ceiling, buyer and split confirmed in the thread before purchase before resuming at full volume.
5. If it cannot be verified, treat the task as not done, keep the manual fallback, and record the fault for support.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For group gift coordination specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is one person paying before the group agreed the amount. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Ceiling, buyer and split confirmed in the thread before purchase.
- The deliverable itself (a group gift shortlist with a per-person ceiling and one buyer) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- WhatsApp and SMS channels are NOT VERIFIED; the official messages page lists iMessage and Telegram
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Maverick overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
