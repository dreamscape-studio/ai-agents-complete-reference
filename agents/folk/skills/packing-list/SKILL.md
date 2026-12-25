---
name: packing-list
description: "Packing List skill."
---

# Packing list skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Trip-specific packing list with weather and activity inputs.

## Folk-specific setup

State destination, dates, activities, baggage limit; ask for checklist format and last-day reminder.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Medicines and documents stay your responsibility; double-check personally.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Handle this: trip-specific packing list with weather and activity inputs. Dates are Monday 18 October at 14:45, party of 5; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For trip-specific packing list with weather and activity inputs, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (trip-specific packing list with weather and activity inputs), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Medicines and documents stay your responsibility; double-check personally — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A delay, gate, or schedule change alert arrives after the decision point it was meant to inform.** Recovery: Set the alert threshold and cadence around your decision points, and verify critical changes directly with the airline or venue.
- **Reminders multiply until they are ignored, including the one that mattered.** Recovery: Cap reminder volume, merge duplicates, and review after a week which reminders actually changed behaviour.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in packing list, that means 'trip-specific packing list with weather and activity inputs' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm names on the booking match ID exactly, letter for letter.
- [ ] Open the provider confirmation yourself and match names, dates, times with timezone, and total.
- [ ] Evidence for packing list is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for packing list were confirmed before starting, in particular: State destination, dates, activities, baggage limit; ask for checklist format and last-day reminder.
- [ ] The approval gate held: nothing in packing list was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Location sharing for a trip stays time-boxed: share the itinerary only with named people and stop sharing after return.
- Keep your own copies of confirmations outside the agent, so a shutdown or lockout cannot strand a trip.
- Passport, ID, and payment details never go into chat; enter them only on the provider's own checkout.
- Folk-specific, applied to packing list: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Pet/plant care instructions given to others are written down exactly, including medication or feeding limits, not paraphrased.

## Capability grounding

For packing list (trip-specific packing list with weather and activity inputs), this skill rests on documented Folk capability: practical help and agent actions under the terms (browse, use tools, connect authorised services, schedule, remember), with optional Plaid bank link described as read-only balances/transactions that cannot move money, and a Google read-only option where Folk can see but never send, edit or delete (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
