---
name: maverick-jira-ticket-update-skill
description: Jira ticket update discipline with Maverick. Use when the deliverable is a ticket transition or comment proposed with its current state and the approval gate must stay human.
---

# Jira ticket update discipline (Maverick)

[Maverick overview](../../README.md) | [All Maverick skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever Jira ticket update lands on you and the deliverable is a ticket transition or comment proposed with its current state.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a reported Jira integration
- Deliverable: a ticket transition or comment proposed with its current state
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: from-state and to-state shown before approval

## Steps

1. State the outcome in one sentence: a ticket transition or comment proposed with its current state, from a reported Jira integration, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify from-state and to-state shown before approval.
4. Approve the exact action only; treat moving a ticket past a review step it has not passed as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For Jira ticket update specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is moving a ticket past a review step it has not passed. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- From-state and to-state shown before approval.
- The deliverable itself (a ticket transition or comment proposed with its current state) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- Pro is reported to cap connected apps at 20, so connection choice matters more than catalogue size.
- What counts as one of the 500 Pro tasks, free-tier allowances, rollover, languages beyond English and country availability are NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a board where Jonas's ticket has sat in review since Thursday and three related issues describe the same bug. The job is a ticket transition or comment proposed with its current state. Hand Maverick the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: a reported Jira integration, opened and checked before the request is sent
- Plus, stated up front: the exact project or queue, which statuses you may change, and what must only be reported, never edited.

Request: "A ticket transition or comment proposed with its current state. Constraints: the exact project or queue, which statuses you may change, and what must only be reported, never edited. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: From-state and to-state shown before approval, produced for the Thursday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — moving a ticket past a review step it has not passed.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A bulk update closes or reassigns tickets that only looked like duplicates.** Recovery: preview the exact list before applying, and keep an undo path (export or activity log) for the batch.
- **A status is changed to match the summary the agent wanted to give, not the work's real state.** Recovery: verify status against the linked artefact (commit, reply, delivery) before accepting the change.
- **Customer or client details from a ticket are pasted into another tool to 'add context'.** Recovery: link to the record instead of copying its contents across systems.

## Verification checklist

- [ ] The evidence this skill promises actually exists: from-state and to-state shown before approval.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify from-state and to-state shown before approval".
- [ ] Changed records match the previewed list exactly.
- [ ] Each status change is backed by its linked artefact.
- [ ] No personal data was copied into a second system.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Write access to work systems is scoped to the queues named in the task; everything else is read-only.
- Customer data stays in its system of record; summaries carry IDs and links, not copied personal details.
- Bulk changes always preview first and keep a reversible record.
- Maverick-specific boundary: the permission prompt is the control, so approval fatigue is the risk — read recipient, amount, date and wording on every prompt, and keep payments and messages to employers, family and officials in a slow lane. In group chats, other participants' messages are processed, so tell the group Maverick is present; limited human review for product improvement can be opted out of by email (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Maverick capability: connected apps (a secondary directory lists 28 named integrations; the exact current catalogue is NOT VERIFIED) (see [capabilities](../../capabilities.md)). The safety rules above follow [Maverick safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Maverick sources.
## Related

- [Maverick overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
