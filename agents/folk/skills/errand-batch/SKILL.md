---
name: errand-batch
description: "Errand Batch skill."
---

# Errand batch skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Collect errands during the week and batch them by area/day.

## Folk-specific setup

Text errands as they occur; ask for Saturday batch sorted by location and opening hours to verify.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Opening hours change; verify before travelling.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Organise this: collect errands during the week and batch them by area/day. Batch it into one list with dates and owners, remind me at Sunday 25 April evening, and ask before ordering, booking, or messaging anyone about it."

**Run.** For collect errands during the week and batch them by area/day, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back one dated list with each item's owner, next action, and the reminder that will fire, tied to this job (collect errands during the week and batch them by area/day), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Opening hours change; verify before travelling — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A recurring chore drifts because the interval was set from the wrong start date, and it is discovered only when it fails.** Recovery: Anchor intervals to the last actual completion date and log completions, not just reminders sent.
- **An errand batch assumes a shop, service, or person is available and the whole batch collapses on the day.** Recovery: Confirm opening hours/availability from the source before the run, and name a fallback for the critical item.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in errand batch, that means 'collect errands during the week and batch them by area/day' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Walk the list against reality once: dates, owners, and supplies physically present.
- [ ] Confirm the reminder fired at the agreed time and reached the person who owns the item.
- [ ] Evidence for errand batch is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for errand batch were confirmed before starting, in particular: Text errands as they occur; ask for Saturday batch sorted by location and opening hours to verify.
- [ ] The approval gate held: nothing in errand batch was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Location and routine patterns (when the home is empty) are sensitive; share them only with named people who need them.
- Contractors get the minimum access (time-boxed codes, named rooms) and it is revoked after the job.
- Ordering, booking services, or giving a home address/access details to a third party waits for your explicit yes.
- Folk-specific, applied to errand batch: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.

## Capability grounding

For errand batch (collect errands during the week and batch them by area/day), this skill rests on documented Folk capability: practical help and agent actions under the terms (browse, use tools, connect authorised services, schedule, remember), with optional Plaid bank link described as read-only balances/transactions that cannot move money, and a Google read-only option where Folk can see but never send, edit or delete (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
