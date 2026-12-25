---
name: calendar-conflict-resolution
description: "Instinct skill: Calendar conflict resolution. Two commitments collide and one must move."
---

# Instinct skill: Calendar conflict resolution

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Two commitments collide and one must move.

## Inputs to gather first

- Both events
- Which is movable
- People affected
- Hard constraints

## Workflow

1. Identify which event has external attendees and which is solo
2. Check reschedule cost for each
3. Propose the move to the affected people for approval
4. Confirm the freed slot is actually released

## Approval gate

Never let the agent decline an invitation in your name without your approval of the wording.

## Evidence of done

One event moved with acceptances, the other untouched, no silent double-booking

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.
## Worked example

Concrete case: a week where two fixed commitments collide, one movable meeting has three possible slots, and a protected block (family time, focus time, quiet hours) must not be traded away silently.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Both events.
- Which is movable.
- People affected.
- Hard constraints.

You state the outcome in one sentence — "Two commitments collide and one must move." — plus the bounds: £180 ceiling where spend applies, decision before the end of the month, nothing committed after Friday without a fresh yes.

Instinct works the reversible steps first — in this skill that includes: propose the move to the affected people for approval. It reports options and evidence before any committing step, not after.

Approval moment: Never let the agent decline an invitation in your name without your approval of the wording. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: One event moved with acceptances, the other untouched, no silent double-booking. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Timezone conversion error.** An invite created in one zone displays an hour off for a participant elsewhere. Recovery: restate the event in each participant's local time in the confirmation, and fix the stored zone rather than adding a compensating hour.
- **Silent erosion of protected time.** Small 'just this once' moves eat the quiet hours or focus block the rules were meant to defend. Recovery: restore the block, log the exception explicitly, and make the agent ask before touching protected time again.
- **Double-booking created while fixing a conflict.** The moved event lands on top of a third commitment the agent did not check. Recovery: re-read the full calendar after every change, undo the clashing move, and require a conflict check across all connected calendars before confirming.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: one event moved with acceptances, the other untouched, no silent double-booking.
- [ ] Approval gate respected: never let the agent decline an invitation in your name without your approval of the wording. Confirm the approval you gave matches what was actually executed.
- [ ] No overlaps remain across connected calendars in the affected window.
- [ ] Everyone affected received the update through the calendar, not only a chat message.
- [ ] The calendar itself (not the summary) shows the final times, zones and attendees for every changed event.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- No event is moved, declined or cancelled in someone else's name without approval naming the event and the affected people.
- Calendar details (titles, locations, attendees) are shared only with the people already on the invite.
- Quiet-hours and escalation rules are explicit: what may interrupt, through which channel, and what waits until morning.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

This skill rests on documented Instinct capabilities in [capabilities](../../capabilities.md): "Connect to email, calendar, documents and shopping applications". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: general availability is NOT VERIFIED (access has been invite/waitlist controlled).

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
