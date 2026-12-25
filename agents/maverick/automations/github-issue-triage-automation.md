# Automating GitHub issue triage with a silence rule (Maverick)

[Maverick overview](../README.md) | [All Maverick automations](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when GitHub issue triage should happen on a trigger without you remembering, but only while a silence rule stops it becoming noise.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a reported GitHub integration
- Deliverable: issues labelled or commented on only after approval
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: repository and issue number in every prompt

## Steps

1. Write the trigger in one sentence: what event in a reported GitHub integration starts GitHub issue triage, and what must never trigger it.
2. Define the output as issues labelled or commented on only after approval, plus a silence rule: no message when nothing changed.
3. Add a stop condition and an expiry or review date before switching it on.
4. Observe one full cycle including a no-news period; verify repository and issue number in every prompt.
5. If it fires wrongly or risks closing or commenting on the wrong repository's issue, pause it first and diagnose second.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For GitHub issue triage specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is closing or commenting on the wrong repository's issue. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Repository and issue number in every prompt.
- The deliverable itself (issues labelled or commented on only after approval) is visible and matches the approved proposal.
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
