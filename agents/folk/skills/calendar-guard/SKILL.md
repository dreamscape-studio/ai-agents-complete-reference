---
name: calendar-guard
description: "Calendar Guard skill."
---

# Calendar guard skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Daily schedule summary, conflict warnings, and prep reminders.

## Folk-specific setup

Connect Google Calendar read-only; set summary time, conflict threshold, and travel-buffer rules.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Confirm timezone after travel; calendar invites can carry wrong zones.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Sort this out: daily schedule summary, conflict warnings, and prep reminders. My hard constraints are Sunday 31 January at 15:45 and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For daily schedule summary, conflict warnings, and prep reminders, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (daily schedule summary, conflict warnings, and prep reminders), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Confirm timezone after travel; calendar invites can carry wrong zones — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A timezone or daylight-saving shift moves the event by an hour and nobody notices until the day.** Recovery: State timezone explicitly on every entry and re-check entries created across a DST boundary.
- **The output is built from an outdated copy, so correct-looking work answers the wrong version.** Recovery: Name the source file and its modified date in the brief; verify version before work starts and again before delivery.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in calendar guard, that means 'daily schedule summary, conflict warnings, and prep reminders' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Open the calendar entry yourself and match time, timezone, attendees, and location/link.
- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Evidence for calendar guard is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for calendar guard were confirmed before starting, in particular: Connect Google Calendar read-only; set summary time, conflict threshold, and travel-buffer rules.
- [ ] The approval gate held: nothing in calendar guard was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.
- Folk-specific, applied to calendar guard: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Originals are never overwritten by an agent draft; work on copies and keep your own export of anything important.

## Capability grounding

No documented Folk capability in [Capabilities](../../capabilities.md) matches 'daily schedule summary, conflict warnings, and prep reminders' directly, so treat agent support for this exact workflow as NOT VERIFIED; the safety rules in [Safety and privacy](../../safety-and-privacy.md) still apply. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
