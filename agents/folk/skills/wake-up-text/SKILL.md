---
name: wake-up-text
description: "Wake Up Text skill."
---

# Wake-up text skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

A short morning text with first commitment and one goal line.

## Folk-specific setup

Set wake time by weekday/weekend, content sections, and snooze/stop replies.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

A text is not an alarm clock; keep a real alarm for critical mornings.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Watch this for me: a short morning text with first commitment and one goal line. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on the evening before 03 May or when I say stop. Quiet hours always apply."

**Run.** For a short morning text with first commitment and one goal line, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (a short morning text with first commitment and one goal line), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **A text is not an alarm clock; keep a real alarm for critical mornings — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Duplicate alerts for one change arrive on two channels and contradictory actions follow.** Recovery: One alerting channel per watch; other channels get the digest, and every alert carries the observed timestamp.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in wake-up text, that means 'a short morning text with first commitment and one goal line' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Evidence for wake-up text is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for wake-up text were confirmed before starting, in particular: Set wake time by weekday/weekend, content sections, and snooze/stop replies.
- [ ] The approval gate held: nothing in wake-up text was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Alert channels respect the same quiet hours as every other proactive message.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- Folk-specific, applied to wake-up text: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.

## Capability grounding

For wake-up text (a short morning text with first commitment and one goal line), this skill rests on documented Folk capability: messaging-native contact in the iOS app, on the web, or over iMessage, Telegram or WhatsApp, where characters and routines can text you first (good-morning messages, check-ins, reminders) and do not text at night per the FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
