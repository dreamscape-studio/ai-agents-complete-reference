---
name: workout-accountability
description: "Workout Accountability skill."
---

# Workout accountability skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Gym-day check-ins, session logging, and weekly review by text.

## Folk-specific setup

Set training days, check-in time, log format (exercise, sets, effort), and rest-day rules.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Folk is not a coach or clinician; stop and seek advice for pain or injury.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Support this routine: gym-day check-ins, session logging, and weekly review by text. Check in at the evening before 22 August, keep it to one short message, and never present tracking as medical advice. If I report symptoms, tell me to contact a professional instead of interpreting them."

**Run.** For gym-day check-ins, session logging, and weekly review by text, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a dated log entry you can show a clinician: what was taken/done, when, and any note you added, tied to this job (gym-day check-ins, session logging, and weekly review by text), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Folk is not a coach or clinician; stop and seek advice for pain or injury — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Sensitive health context resurfaces in an unrelated chat or shared thread.** Recovery: Audit memory for health entries, erase what need not persist, and never discuss it in group or character chats.
- **A vendor or model claim is taken at face value and the workflow is built on a capability that does not exist as described.** Recovery: Verify the decisive claim on the official source or a low-stakes test before building on it; mark the rest NOT VERIFIED.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in workout accountability, that means 'gym-day check-ins, session logging, and weekly review by text' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm what health entries exist in memory and erase anything the routine no longer needs.
- [ ] Compare the log against the physical source (pill organiser, device, appointment card) for the last seven days.
- [ ] Evidence for workout accountability is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for workout accountability were confirmed before starting, in particular: Set training days, check-in time, log format (exercise, sets, effort), and rest-day rules.
- [ ] The approval gate held: nothing in workout accountability was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- The agent is not a therapist, doctor, or substitute for professional advice; crisis or medical decisions go to qualified humans.
- Never change medication, dosage, or treatment based on agent output; confirm with the prescriber or pharmacist.
- Emergency information stays with humans and official records, not only in agent memory.
- Folk-specific, applied to workout accountability: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.

## Capability grounding

For workout accountability (gym-day check-ins, session logging, and weekly review by text), this skill rests on documented Folk capability: practical help and agent actions under the terms (browse, use tools, connect authorised services, schedule, remember), with optional Plaid bank link described as read-only balances/transactions that cannot move money, and a Google read-only option where Folk can see but never send, edit or delete (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
