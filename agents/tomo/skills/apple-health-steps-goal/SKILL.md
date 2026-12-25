---
name: tomo-apple-health-steps-goal
description: Apple Health steps goal with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Apple Health steps goal — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Steps and distance feeding accountability.

## What you provide
- Daily step target and walking windows.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including daily step target and walking windows.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
Progress tomo can reference without manual logging.

## Guardrail
Only authorise healthkit categories you want used.

## Worked example

Illustrative, not a transcript. Situation: you set a target for a step goal starting Thursday 21 January 2027 and want proof you will actually send. The skill's job here: Steps and distance feeding accountability.

- **Input you send Tomo:** "Apple Health steps goal. I am giving you: Daily step target and walking windows. Constraints: start/review date Thursday 21 January 2027, and remind and log only; do not change the plan, dose or target on your own. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** Progress tomo can reference without manual logging. In this example that means a trend note that separates measured data from estimates, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** advice that treats a coaching check-in as medical guidance, or a trend built on missing days presented as complete.

## Failure modes and recovery

- **Shame spiral:** missed days trigger harsher messages and you stop replying. Recovery: shrink the action, change timing, restart small; ignoring texts is the signal to redesign.
- **Advice overreach:** general wellness coaching drifts into diagnosis or treatment. Recovery: keep the agent to reminders/logging; medical questions go to a clinician.
- **Load jump:** training or targets increase faster than recovery allows. Recovery: gradual progression, rest days named in advance, pain/illness overrides the plan.
- **Ignoring the caution above:** Only authorise healthkit categories you want used. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: progress tomo can reference without manual logging.
- [ ] The next step is small enough you would do it on a bad day.
- [ ] The log matches the source data (device/app) for the days sampled.
- [ ] The read-back matches your inputs exactly: Daily step target and walking windows.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Only authorise healthkit categories you want used.
- This is coaching and logging, not medical, psychiatric or therapeutic advice; emergencies go to local emergency services.
- Health data is shared with groups only if you explicitly choose it, item by item.
- A group chat is not private: Tomo receives everything in it and replies are visible to all participants.

## Capability grounding

This skill relies on Apple Health access (activity, workouts, steps, sleep, heart rate, body measurements) with explicit consent, for coaching/reminders (documented in the privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: medical accuracy of any coaching output is NOT VERIFIED; it is not medical advice. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
