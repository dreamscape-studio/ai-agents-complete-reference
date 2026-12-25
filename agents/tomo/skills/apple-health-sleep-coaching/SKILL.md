---
name: tomo-apple-health-sleep-coaching
description: Apple Health sleep coaching with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Apple Health sleep coaching — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Sleep data informing proactive reminders.

## What you provide
- Authorised sleep categories in apple health.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including authorised sleep categories in Apple Health.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A bedtime nudge tied to your actual pattern.

## Guardrail
Health data is documented as not sold or used for advertising.

## Worked example

Illustrative, not a transcript. Situation: you set a target for your sleep schedule starting Saturday 30 January 2027 and want proof you will actually send. The skill's job here: Sleep data informing proactive reminders.

- **Input you send Tomo:** "Apple Health sleep coaching. I am giving you: Authorised sleep categories in apple health. Constraints: start/review date Saturday 30 January 2027, and remind and log only; do not change the plan, dose or target on your own. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A bedtime nudge tied to your actual pattern. In this example that means a dated log entry (number, photo or done/not-done) you sent yourself, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** advice that treats a coaching check-in as medical guidance, or a trend built on missing days presented as complete.

## Failure modes and recovery

- **Advice overreach:** general wellness coaching drifts into diagnosis or treatment. Recovery: keep the agent to reminders/logging; medical questions go to a clinician.
- **Load jump:** training or targets increase faster than recovery allows. Recovery: gradual progression, rest days named in advance, pain/illness overrides the plan.
- **Missing-data trend:** gaps are silently treated as zeros or as success. Recovery: mark missing days as missing; trends state their coverage.
- **Ignoring the caution above:** Health data is documented as not sold or used for advertising. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a bedtime nudge tied to your actual pattern.
- [ ] The next step is small enough you would do it on a bad day.
- [ ] The log matches the source data (device/app) for the days sampled.
- [ ] The read-back matches your inputs exactly: Authorised sleep categories in apple health.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Health data is documented as not sold or used for advertising.
- This is coaching and logging, not medical, psychiatric or therapeutic advice; emergencies go to local emergency services.
- Health data is shared with groups only if you explicitly choose it, item by item.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on Apple Health access (activity, workouts, steps, sleep, heart rate, body measurements) with explicit consent, for coaching/reminders (documented in the privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: medical accuracy of any coaching output is NOT VERIFIED; it is not medical advice. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
