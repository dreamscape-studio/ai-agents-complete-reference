---
name: plant-care
description: "Plant Care skill."
---

# Plant care skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Watering and feeding schedule by plant and season.

## Folk-specific setup

List plants, light, pot size, last watered; ask for check-soil-first reminders.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Overwatering kills; Folk cannot see soil unless you report it.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Organise this: watering and feeding schedule by plant and season. Batch it into one list with dates and owners, remind me at Tuesday 26 October, before 17:00, and ask before ordering, booking, or messaging anyone about it."

**Run.** For watering and feeding schedule by plant and season, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back one dated list with each item's owner, next action, and the reminder that will fire, tied to this job (watering and feeding schedule by plant and season), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Overwatering kills; Folk cannot see soil unless you report it — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **An errand batch assumes a shop, service, or person is available and the whole batch collapses on the day.** Recovery: Confirm opening hours/availability from the source before the run, and name a fallback for the critical item.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in plant care, that means 'watering and feeding schedule by plant and season' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm the reminder fired at the agreed time and reached the person who owns the item.
- [ ] Confirm owners accepted their items; an unowned list item is a future miss.
- [ ] Evidence for plant care is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for plant care were confirmed before starting, in particular: List plants, light, pot size, last watered; ask for check-soil-first reminders.
- [ ] The approval gate held: nothing in plant care was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Ordering, booking services, or giving a home address/access details to a third party waits for your explicit yes.
- Pet/plant care instructions given to others are written down exactly, including medication or feeding limits, not paraphrased.
- Insurance, warranty, and serial-number records stay in your own files, not only in chat history.
- Folk-specific, applied to plant care: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.

## Capability grounding

For plant care (watering and feeding schedule by plant and season), this skill rests on documented Folk capability: practical help and agent actions under the terms (browse, use tools, connect authorised services, schedule, remember), with optional Plaid bank link described as read-only balances/transactions that cannot move money, and a Google read-only option where Folk can see but never send, edit or delete (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
