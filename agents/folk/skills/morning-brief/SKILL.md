---
name: morning-brief
description: "Morning Brief skill."
---

# Morning brief skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Start the day with weather, first calendar event, and one stated priority in a single short text.

## Folk-specific setup

Install or request a daily brief skill; set time, timezone, sections, and a five-line cap; connect calendar read-only if you want events included.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Drop news or weather sections you never read; a brief you skim past is noise.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Watch this for me: start the day with weather, first calendar event, and one stated priority in a single short text. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Sunday 29 August evening or when I say stop. Quiet hours always apply."

**Run.** For start the day with weather, first calendar event, and one stated priority in a single short text, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (start the day with weather, first calendar event, and one stated priority in a single short text), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Drop news or weather sections you never read; a brief you skim past is noise — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **A timezone or daylight-saving shift moves the event by an hour and nobody notices until the day.** Recovery: State timezone explicitly on every entry and re-check entries created across a DST boundary.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in morning brief, that means 'start the day with weather, first calendar event, and one stated priority in a single short text' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Evidence for morning brief is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for morning brief were confirmed before starting, in particular: Install or request a daily brief skill; set time, timezone, sections, and a five-line cap; connect calendar read-only if you want events included.
- [ ] The approval gate held: nothing in morning brief was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Alert channels respect the same quiet hours as every other proactive message.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Folk-specific, applied to morning brief: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Calendar edits and invites are external actions: exact attendees, time, and wording get your yes first.

## Capability grounding

For morning brief (start the day with weather, first calendar event, and one stated priority in a single short text), this skill rests on documented Folk capability: messaging-native contact in the iOS app, on the web, or over iMessage, Telegram or WhatsApp, where characters and routines can text you first (good-morning messages, check-ins, reminders) and do not text at night per the FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
