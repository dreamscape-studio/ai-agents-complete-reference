---
name: home-maintenance
description: "Home Maintenance skill."
---

# Home maintenance skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Seasonal reminders for filters, batteries, servicing, and checks.

## Folk-specific setup

List home systems, last-done dates, intervals, and reminder lead times.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Gas/electrical work needs qualified professionals, not text guidance.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Organise this: seasonal reminders for filters, batteries, servicing, and checks. Batch it into one list with dates and owners, remind me at Friday 23 April, before 21:00, and ask before ordering, booking, or messaging anyone about it."

**Run.** For seasonal reminders for filters, batteries, servicing, and checks, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back one dated list with each item's owner, next action, and the reminder that will fire, tied to this job (seasonal reminders for filters, batteries, servicing, and checks), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Gas/electrical work needs qualified professionals, not text guidance — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **An errand batch assumes a shop, service, or person is available and the whole batch collapses on the day.** Recovery: Confirm opening hours/availability from the source before the run, and name a fallback for the critical item.
- **Reminders multiply until they are ignored, including the one that mattered.** Recovery: Cap reminder volume, merge duplicates, and review after a week which reminders actually changed behaviour.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in home maintenance, that means 'seasonal reminders for filters, batteries, servicing, and checks' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm the reminder fired at the agreed time and reached the person who owns the item.
- [ ] Confirm owners accepted their items; an unowned list item is a future miss.
- [ ] Evidence for home maintenance is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for home maintenance were confirmed before starting, in particular: List home systems, last-done dates, intervals, and reminder lead times.
- [ ] The approval gate held: nothing in home maintenance was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Insurance, warranty, and serial-number records stay in your own files, not only in chat history.
- Location and routine patterns (when the home is empty) are sensitive; share them only with named people who need them.
- Contractors get the minimum access (time-boxed codes, named rooms) and it is revoked after the job.
- Folk-specific, applied to home maintenance: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.

## Capability grounding

For home maintenance (seasonal reminders for filters, batteries, servicing, and checks), this skill rests on documented Folk capability: practical help and agent actions under the terms (browse, use tools, connect authorised services, schedule, remember), with optional Plaid bank link described as read-only balances/transactions that cannot move money, and a Google read-only option where Folk can see but never send, edit or delete (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
