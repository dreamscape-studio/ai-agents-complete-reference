---
name: tomo-screen-time-accountability
description: Screen-time accountability with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Screen-time accountability — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Sharing a screen-time report for accountability.

## What you provide
- The report period and the apps you want to reduce.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including the report period and the apps you want to reduce.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
One reduction target for the next week.

## Guardrail
Do not share reports that reveal other people's messages.

## Worked example

Illustrative, not a transcript. Situation: two goals compete for the same hour and a screen-time limit keeps losing. The skill's job here: Sharing a screen-time report for accountability.

- **Input you send Tomo:** "Screen-time accountability. I am giving you: The report period and the apps you want to reduce. Constraints: start/review date Wednesday 27 January 2027, and check in at the agreed cadence only, and pause immediately if I say pause. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** One reduction target for the next week. In this example that means a streak/tally you can see, with misses recorded honestly, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a streak that stays "alive" because misses were quietly forgiven after the fact.

## Failure modes and recovery

- **Check-in fatigue:** messages arrive at the wrong time and get ignored. Recovery: move timing, cut frequency, or change proof format before quitting the goal.
- **Memory error compounding:** the agent remembers the wrong target/cadence and every check-in repeats it. Recovery: read-back at setup and correct immediately, in the same thread.
- **Goal pile-up:** new goals are added without parking old ones. Recovery: one active push at a time; parked goals get a restart date or are dropped explicitly.
- **Ignoring the caution above:** Do not share reports that reveal other people's messages. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: one reduction target for the next week.
- [ ] The remembered target/cadence read back exactly as agreed.
- [ ] After one week there is a keep/shrink/drop decision based on evidence.
- [ ] The read-back matches your inputs exactly: The report period and the apps you want to reduce.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Do not share reports that reveal other people's messages.
- Accountability is opt-in and revocable; pausing check-ins must be one message, no argument.
- Proof photos/screenshots are cropped/redacted so they do not leak balances, addresses or other people.
- A group chat is not private: Tomo receives everything in it and replies are visible to all participants.

## Capability grounding

This skill relies on text-first chat with goal memory and proactive check-ins about habits and progress (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
