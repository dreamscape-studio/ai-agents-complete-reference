---
name: tomo-tracker-app-iteration
description: Tracker app iteration with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Tracker app iteration — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Improving a generated tracker after a week of use.

## What you provide
- What you actually logged and what you ignored.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including what you actually logged and what you ignored.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A smaller tracker matched to real behaviour.

## Guardrail
Fewer fields logged daily beats a rich tracker abandoned.

## Worked example

Illustrative, not a transcript. Situation: a study goal broke after 5 days and needs a restart rule, not a guilt trip. The skill's job here: Improving a generated tracker after a week of use.

- **Input you send Tomo:** "Tracker app iteration. I am giving you: What you actually logged and what you ignored. Constraints: start/review date Monday 18 January 2027, and check in at the agreed cadence only, and pause immediately if I say pause. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A smaller tracker matched to real behaviour. In this example that means a streak/tally you can see, with misses recorded honestly, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a streak that stays "alive" because misses were quietly forgiven after the fact.

## Failure modes and recovery

- **Check-in fatigue:** messages arrive at the wrong time and get ignored. Recovery: move timing, cut frequency, or change proof format before quitting the goal.
- **Memory error compounding:** the agent remembers the wrong target/cadence and every check-in repeats it. Recovery: read-back at setup and correct immediately, in the same thread.
- **Goal pile-up:** new goals are added without parking old ones. Recovery: one active push at a time; parked goals get a restart date or are dropped explicitly.
- **Ignoring the caution above:** Fewer fields logged daily beats a rich tracker abandoned. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a smaller tracker matched to real behaviour.
- [ ] The tally matches the proof you actually sent, misses included.
- [ ] The remembered target/cadence read back exactly as agreed.
- [ ] The read-back matches your inputs exactly: What you actually logged and what you ignored.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Fewer fields logged daily beats a rich tracker abandoned.
- A missed goal is data, not a character verdict; tone stays on the action.
- Accountability is opt-in and revocable; pausing check-ins must be one message, no argument.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on generated trackers in the companion app (workout trackers, budgets, habit streaks, meal logs, savings goals) that adapt over time (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
