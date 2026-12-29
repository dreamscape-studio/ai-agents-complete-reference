---
name: instinct-optician-appointment
description: "Optician appointment with Instinct: booking eye tests with prescription and lens options prepared."
---

# Optician appointment — Instinct skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when booking eye tests with prescription and lens options prepared. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for booking eye tests with prescription and lens options prepared in one sentence, with deadline and timezone
- Source records or links Instinct should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the appointment and prescription record will be filed outside Instinct

## Steps

1. Prepare the inputs below and state the goal for booking eye tests with prescription and lens options prepared in one sentence with its deadline and ceiling.
2. Let Instinct do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the appointment and prescription record in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before buying lenses on an old prescription. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the appointment and prescription record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is buying lenses on an old prescription; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Take a concrete case — a week where two fixed commitments collide, one movable meeting has three possible slots, and a protected block (family time, focus time, quiet hours) must not be traded away silently.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- The goal for booking eye tests with prescription and lens options prepared in one sentence, with deadline and timezone.
- Source records or links Instinct should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the appointment and prescription record will be filed outside Instinct.

You state the outcome in one sentence — "Use this when booking eye tests with prescription and lens options prepared." — plus the bounds: £120 ceiling where spend applies, decision within 48 hours, nothing committed after Monday without a fresh yes.

Instinct works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before buying lenses on an old prescription. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the appointment and prescription record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Timezone conversion error.** An invite created in one zone displays an hour off for a participant elsewhere. Recovery: restate the event in each participant's local time in the confirmation, and fix the stored zone rather than adding a compensating hour.
- **Silent erosion of protected time.** Small 'just this once' moves eat the quiet hours or focus block the rules were meant to defend. Recovery: restore the block, log the exception explicitly, and make the agent ask before touching protected time again.
- **Double-booking created while fixing a conflict.** The moved event lands on top of a third commitment the agent did not check. Recovery: re-read the full calendar after every change, undo the clashing move, and require a conflict check across all connected calendars before confirming.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the appointment and prescription record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before buying lenses on an old prescription. Confirm the approval you gave matches what was actually executed.
- [ ] No overlaps remain across connected calendars in the affected window.
- [ ] Everyone affected received the update through the calendar, not only a chat message.
- [ ] The calendar itself (not the summary) shows the final times, zones and attendees for every changed event.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Calendar details (titles, locations, attendees) are shared only with the people already on the invite.
- Quiet-hours and escalation rules are explicit: what may interrupt, through which channel, and what waits until morning.
- No event is moved, declined or cancelled in someone else's name without approval naming the event and the affected people.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

No single documented capability in [capabilities](../../capabilities.md) maps cleanly onto this exact skill, so treat the fit as NOT VERIFIED: confirm the surface exists on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: exact current official wording on model-training use/opt-out was NOT VERIFIED in the pages checked.

Skill-specific limit already recorded above: General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.

## Related

- [All Instinct skills](../README.md)
- [Instinct overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
