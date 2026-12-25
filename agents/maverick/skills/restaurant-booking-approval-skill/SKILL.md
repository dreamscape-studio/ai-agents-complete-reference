---
name: maverick-restaurant-booking-approval-skill
description: Restaurant booking approval discipline with Maverick. Use when the deliverable is a table proposed with time, party size and cancellation terms and the approval gate must stay human.
---

# Restaurant booking approval discipline (Maverick)

[Maverick overview](../../README.md) | [All Maverick skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Maverick or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever restaurant booking approval lands on you and the deliverable is a table proposed with time, party size and cancellation terms.

Grounding: Maverick is a messaging-native, permission-first assistant reached by iMessage (text a number, no app download and no account) or your own Telegram bot set up from the web app, reported to ask before sending messages, making bookings or paying, with group-chat coordination, connected apps, Google Workspace actions described in its official privacy policy, and Pro-reported persistent memory, scheduled tasks and follow-ups. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a booking task by text
- Deliverable: a table proposed with time, party size and cancellation terms
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: confirmation reference and cancellation deadline kept outside the thread

## Steps

1. State the outcome in one sentence: a table proposed with time, party size and cancellation terms, from a booking task by text, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify confirmation reference and cancellation deadline kept outside the thread.
4. Approve the exact action only; treat approving a booking whose total or terms were never shown as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes at Maverick's approval prompt, before anything is sent, booked, paid, shared or changed in a connected app. For restaurant booking approval specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is approving a booking whose total or terms were never shown. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Confirmation reference and cancellation deadline kept outside the thread.
- The deliverable itself (a table proposed with time, party size and cancellation terms) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Subscriptions auto-renew; official terms require cancelling at least 24 hours before a trial or cycle ends.
- Approval prompts only protect you if you read recipient, amount, date and exact wording instead of rubber-stamping.
- The exact integration catalogue and whether 'hundreds' counts actions rather than apps is NOT VERIFIED
- Pricing context: Free beta reported (iMessage access, group chats, approval prompts); Pro reported at EUR 27/month with 500 tasks/month, 20 connected apps, scheduled tasks and persistent memory; no official pricing page was located, so this is a reported snapshot checked 2026-12-25. Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a Wednesday outing for four people, a USD 210 ceiling, and one guest who cannot arrive before 17:45. The job is a table proposed with time, party size and cancellation terms. Hand Maverick the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: a booking task by text, opened and checked before the request is sent
- Plus, stated up front: party size, arrival window, dietary or access needs, and the cancellation terms you will accept.

Request: "A table proposed with time, party size and cancellation terms. Constraints: party size, arrival window, dietary or access needs, and the cancellation terms you will accept. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Confirmation reference and cancellation deadline kept outside the thread, produced for the Wednesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — approving a booking whose total or terms were never shown.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The option chosen fits the headline price but not the total once fees, taxes or a minimum spend are added.** Recovery: require the all-in total before approval and reject any option quoted without it.
- **Times are quoted in the venue's or another city's time zone, so the plan is an hour wrong on the day.** Recovery: restate every time with its time zone and convert once, in writing, before confirming.
- **A booking is 'confirmed' in chat but no confirmation code or email exists.** Recovery: treat it as unbooked until the confirmation artefact is in your hands; rebook or fall back to the named alternative.

## Verification checklist

- [ ] The evidence this skill promises actually exists: confirmation reference and cancellation deadline kept outside the thread.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify confirmation reference and cancellation deadline kept outside the thread".
- [ ] The all-in total, including fees, is at or under the stated ceiling.
- [ ] Date, start time and time zone match what the group agreed.
- [ ] A confirmation code or email exists outside the chat.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- No non-refundable booking is approved from a summary alone; cancellation terms must be visible first.
- Guest details (names, phone numbers, dietary or medical notes) are shared with a venue only as far as the booking requires.
- A plan that depends on one person's arrival keeps a named fallback, so a delay does not strand the group.
- Maverick-specific boundary: the permission prompt is the control, so approval fatigue is the risk — read recipient, amount, date and wording on every prompt, and keep payments and messages to employers, family and officials in a slow lane. In group chats, other participants' messages are processed, so tell the group Maverick is present; limited human review for product improvement can be opted out of by email (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Maverick capability: permission-before-action for sending, booking and paying (reported) (see [capabilities](../../capabilities.md)). The safety rules above follow [Maverick safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Maverick sources.
## Related

- [Maverick overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
