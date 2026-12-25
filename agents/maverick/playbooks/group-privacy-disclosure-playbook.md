# Playbook: group privacy disclosure from setup to review (Maverick)

[Maverick overview](../README.md) | [All Maverick playbooks](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use as the phased plan for group privacy disclosure: setup, first run, hardening, and the review that decides whether it stays.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: official privacy policy on group chats
- Deliverable: the group told Maverick reads the conversation and who decides
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: disclosure message visible in the thread history

## Steps

1. Phase 1, setup: connect or prepare official privacy policy on group chats with the narrowest scope and write the approval boundary down.
2. Phase 2, first run: produce the group told Maverick reads the conversation and who decides once, slowly, verifying disclosure message visible in the thread history by hand.
3. Phase 3, hardening: add the silence rule, ceiling or checklist that prevents participants sharing sensitive details unaware an AI is processing them.
4. Phase 4, routine: run on cadence, log failures by type, and review the log monthly.
5. Phase 5, review or exit: keep, change or stop based on evidence, and export what must survive either way.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For group privacy disclosure specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is participants sharing sensitive details unaware an AI is processing them. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Disclosure message visible in the thread history.
- The deliverable itself (the group told Maverick reads the conversation and who decides) is visible and matches the approved proposal.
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
