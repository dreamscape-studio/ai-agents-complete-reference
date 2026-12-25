---
name: tomo-language-practice-checkins
description: Language practice check-ins with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Language practice check-ins — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Daily language practice nudges.

## What you provide
- Language, level, and practice format.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including language, level, and practice format.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A daily prompt you answer by text.

## Guardrail
Ai correction can be wrong; verify with a teacher or reference.

## Worked example

Illustrative, not a transcript. Situation: a language practice broke after 4 days and needs a restart rule, not a guilt trip. The skill's job here: Daily language practice nudges.

- **Input you send Tomo:** "Language practice check-ins. I am giving you: Language, level, and practice format. Constraints: start/review date Thursday 21 January 2027, and check in at the agreed cadence only, and pause immediately if I say pause. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A daily prompt you answer by text. In this example that means a streak/tally you can see, with misses recorded honestly, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a streak that stays "alive" because misses were quietly forgiven after the fact.

## Failure modes and recovery

- **Memory error compounding:** the agent remembers the wrong target/cadence and every check-in repeats it. Recovery: read-back at setup and correct immediately, in the same thread.
- **Goal pile-up:** new goals are added without parking old ones. Recovery: one active push at a time; parked goals get a restart date or are dropped explicitly.
- **Oversized start:** the daily minimum is set for your best day, so normal days fail. Recovery: shrink to a bad-day size; consistency beats intensity here.
- **Ignoring the caution above:** Ai correction can be wrong; verify with a teacher or reference. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a daily prompt you answer by text.
- [ ] The remembered target/cadence read back exactly as agreed.
- [ ] After one week there is a keep/shrink/drop decision based on evidence.
- [ ] The read-back matches your inputs exactly: Language, level, and practice format.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Ai correction can be wrong; verify with a teacher or reference.
- A missed goal is data, not a character verdict; tone stays on the action.
- Accountability is opt-in and revocable; pausing check-ins must be one message, no argument.
- A group chat is not private: Tomo receives everything in it and replies are visible to all participants.

## Capability grounding

This skill relies on text-first chat with goal memory and proactive check-ins about habits and progress (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
