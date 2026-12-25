---
name: habit-streak-keeper
description: "Habit Streak Keeper skill."
---

# Habit streak keeper skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

One daily check-in covering all habits with streaks tracked.

## Folk-specific setup

List habits, check-in time, what counts as done, and forgiving miss rules.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Streaks are motivation, not medical advice; adjust goals that cause harm.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Support this routine: one daily check-in covering all habits with streaks tracked. Check in at the evening before 27 June, keep it to one short message, and never present tracking as medical advice. If I report symptoms, tell me to contact a professional instead of interpreting them."

**Run.** For one daily check-in covering all habits with streaks tracked, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a dated log entry you can show a clinician: what was taken/done, when, and any note you added, tied to this job (one daily check-in covering all habits with streaks tracked), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Streaks are motivation, not medical advice; adjust goals that cause harm — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A reminder fires at the wrong time after travel or a schedule change, and a dose or session is missed or doubled.** Recovery: Anchor reminders to timezone-aware times, confirm the new schedule after travel, and log actual intake, not just reminder delivery.
- **Tracking data is treated as a diagnosis, and reassurance replaces professional care.** Recovery: Keep the agent to organising notes and reminders; symptoms, dosage changes, and crisis go to qualified humans.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in habit streak keeper, that means 'one daily check-in covering all habits with streaks tracked' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Compare the log against the physical source (pill organiser, device, appointment card) for the last seven days.
- [ ] Confirm reminder times in your current timezone after any travel or clock change.
- [ ] Evidence for habit streak keeper is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for habit streak keeper were confirmed before starting, in particular: List habits, check-in time, what counts as done, and forgiving miss rules.
- [ ] The approval gate held: nothing in habit streak keeper was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Emergency information stays with humans and official records, not only in agent memory.
- Health data is minimum-necessary: share only what the routine needs, prefer read-only, and review what is remembered monthly.
- Wearable/device data shared for a routine is reviewed for what else it reveals (location, sleep, cycle) before connecting.
- Folk-specific, applied to habit streak keeper: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.

## Capability grounding

For habit streak keeper (one daily check-in covering all habits with streaks tracked), this skill rests on documented Folk capability: messaging-native contact in the iOS app, on the web, or over iMessage, Telegram or WhatsApp, where characters and routines can text you first (good-morning messages, check-ins, reminders) and do not text at night per the FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
