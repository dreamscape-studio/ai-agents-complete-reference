# Google Calendar read-only first — Hark Pro integration

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when connecting Google Calendar read-only so Hark can scout conflicts before it may edit. It is grounded in Hark Pro's documented surfaces: Handoff cloud browser, Projects, Panels, Action Buttons, persistent memory, the encrypted vault, Slack and iMessage/RCS surfaces, and approval checks. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The account and the narrowest scope offered for connecting Google Calendar read-only so Hark can scout conflicts before it may edit
- A harmless test task with a known correct answer from the source app
- The write actions, if any, that may ever be enabled, listed one by one
- Who else can see or use this connection, and who can revoke it
- Where the connection register entry with scope and date and revocation steps will be recorded

## Steps

1. Name the single job this connection must do for connecting Google Calendar read-only so Hark can scout conflicts before it may edit; reject any scope wider than that job needs.
2. Connect through the official sign-in flow only, starting read-only where that option exists, and note the date and scope granted.
3. Run one harmless read task and compare the result with the source app before enabling any write action.
4. Enable writes one action type at a time, each behind the approval gate below, and log the first three results.
5. Record how to disconnect and revoke in the connection register, then test that revocation path is findable in under two minutes.

## Approval gate

Stop and get an explicit yes before granting edit or delete rights on a shared family calendar. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the connection register entry with scope and date exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.
- Whether Hark Pro supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is granting edit or delete rights on a shared family calendar; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Hark Pro integrations](README.md)
- [Hark Pro overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
