---
name: study-companion
description: "Study Companion skill."
---

# Study companion skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Turn syllabus, notes, and deadlines into a plan with quizzes and reminders.

## Folk-specific setup

Share course files or notes in thread, list exam dates, choose sprint length, and ask for one-question-at-a-time quizzes.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Check generated questions against source notes; Folk can invent plausible errors.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Coach this: turn syllabus, notes, and deadlines into a plan with quizzes and reminders. Sessions at the evening before 01 August, quiz me from my own notes, track what I miss, and keep check-ins to one short message. No completing assessed work for me."

**Run.** For turn syllabus, notes, and deadlines into a plan with quizzes and reminders, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a dated record of questions attempted, misses by topic, and the next session's target, tied to this job (turn syllabus, notes, and deadlines into a plan with quizzes and reminders), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Check generated questions against source notes; Folk can invent plausible errors — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Streak pressure rewards opening the app rather than learning, and misses stop being recorded honestly.** Recovery: Track attempted questions and miss rate, not just streaks; review the miss list weekly.
- **A shared/published item exposes more than intended because its visibility setting was never checked.** Recovery: Check private-versus-published before sharing any link, and re-check after edits; public listings may go through safety checks but visibility is your control.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in study companion, that means 'turn syllabus, notes, and deadlines into a plan with quizzes and reminders' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm the next session is scheduled at a time that survives your real calendar.
- [ ] Compare quiz questions against your source notes for accuracy and coverage.
- [ ] Evidence for study companion is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for study companion were confirmed before starting, in particular: Share course files or notes in thread, list exam dates, choose sprint length, and ask for one-question-at-a-time quizzes.
- [ ] The approval gate held: nothing in study companion was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Group study threads follow the same privacy rules as any group chat.
- Study data stays minimum-necessary; do not paste other students' work or private details into shared threads.
- Accommodations and deadlines from official sources override any plan the agent generates.
- Folk-specific, applied to study companion: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Passwords, codes, IDs, and other people's private details do not belong in memory, stories, or shared items.

## Capability grounding

For study companion (turn syllabus, notes, and deadlines into a plan with quizzes and reminders), this skill rests on documented Folk capability: practical help such as turning notes into a quiz, finding an item in a screenshot, setting a reminder, looking something up, and inbox help; terms describe browsing, tools, connected services you authorise, writing code, scheduling work and remembering context (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
