---
name: medication-reminder
description: "Medication Reminder skill."
---

# Medication reminder skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Simple dose-time reminders with taken/missed logging.

## Folk-specific setup

Enter schedule exactly as prescribed, reminder times, and escalation if missed; keep details minimal.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Reminders only, never dosage advice; confirm changes with prescriber/pharmacist.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Sort this out: simple dose-time reminders with taken/missed logging. My hard constraints are Wednesday 03 March, before 20:00 and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For simple dose-time reminders with taken/missed logging, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (simple dose-time reminders with taken/missed logging), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Reminders only, never dosage advice; confirm changes with prescriber/pharmacist — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **Tracking data is treated as a diagnosis, and reassurance replaces professional care.** Recovery: Keep the agent to organising notes and reminders; symptoms, dosage changes, and crisis go to qualified humans.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in medication reminder, that means 'simple dose-time reminders with taken/missed logging' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Confirm reminders fire at the lead time you actually need, in your timezone.
- [ ] Evidence for medication reminder is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for medication reminder were confirmed before starting, in particular: Enter schedule exactly as prescribed, reminder times, and escalation if missed; keep details minimal.
- [ ] The approval gate held: nothing in medication reminder was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Declining or moving someone else's meeting is communicated, never done silently.
- Calendar edits and invites are external actions: exact attendees, time, and wording get your yes first.
- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Folk-specific, applied to medication reminder: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Health data is minimum-necessary: share only what the routine needs, prefer read-only, and review what is remembered monthly.

## Capability grounding

For medication reminder (simple dose-time reminders with taken/missed logging), this skill rests on documented Folk capability: messaging-native contact in the iOS app, on the web, or over iMessage, Telegram or WhatsApp, where characters and routines can text you first (good-morning messages, check-ins, reminders) and do not text at night per the FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
