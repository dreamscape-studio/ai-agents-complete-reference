---
name: reading-streak
description: "Reading Streak skill."
---

# Reading streak skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Daily reading check-in with page/chapter logging.

## Folk-specific setup

Name book, daily target, check-in time, and weekly recap format.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Keep targets humane; missed days reset the plan, not your worth.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Support this routine: daily reading check-in with page/chapter logging. Check in at the evening before 12 October, keep it to one short message, and never present tracking as medical advice. If I report symptoms, tell me to contact a professional instead of interpreting them."

**Run.** For daily reading check-in with page/chapter logging, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a dated log entry you can show a clinician: what was taken/done, when, and any note you added, tied to this job (daily reading check-in with page/chapter logging), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Keep targets humane; missed days reset the plan, not your worth — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Sensitive health context resurfaces in an unrelated chat or shared thread.** Recovery: Audit memory for health entries, erase what need not persist, and never discuss it in group or character chats.
- **A reminder fires at the wrong time after travel or a schedule change, and a dose or session is missed or doubled.** Recovery: Anchor reminders to timezone-aware times, confirm the new schedule after travel, and log actual intake, not just reminder delivery.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in reading streak, that means 'daily reading check-in with page/chapter logging' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm what health entries exist in memory and erase anything the routine no longer needs.
- [ ] Compare the log against the physical source (pill organiser, device, appointment card) for the last seven days.
- [ ] Evidence for reading streak is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for reading streak were confirmed before starting, in particular: Name book, daily target, check-in time, and weekly recap format.
- [ ] The approval gate held: nothing in reading streak was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Health data is minimum-necessary: share only what the routine needs, prefer read-only, and review what is remembered monthly.
- Wearable/device data shared for a routine is reviewed for what else it reveals (location, sleep, cycle) before connecting.
- The agent is not a therapist, doctor, or substitute for professional advice; crisis or medical decisions go to qualified humans.
- Folk-specific, applied to reading streak: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.

## Capability grounding

For reading streak (daily reading check-in with page/chapter logging), this skill rests on documented Folk capability: messaging-native contact in the iOS app, on the web, or over iMessage, Telegram or WhatsApp, where characters and routines can text you first (good-morning messages, check-ins, reminders) and do not text at night per the FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
