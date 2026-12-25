---
name: tomo-wake-up-window-game
description: Wake-up window game with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Wake-up window game — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
A morning game that only unlocks in a planned wake window.

## What you provide
- Target wake time and acceptable window.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including target wake time and acceptable window.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A wake routine tomo can nudge you through.

## Guardrail
Do not set a window that encourages unsafe sleep restriction.

## Worked example

Illustrative, not a transcript. Situation: data for your wake-up window looks wrong for Thursday 21 January 2027 (a gap, a spike) and would skew the trend. The skill's job here: A morning game that only unlocks in a planned wake window.

- **Input you send Tomo:** "Wake-up window game. I am giving you: Target wake time and acceptable window. Constraints: start/review date Thursday 21 January 2027, and remind and log only; do not change the plan, dose or target on your own. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A wake routine tomo can nudge you through. In this example that means a dated log entry (number, photo or done/not-done) you sent yourself, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** advice that treats a coaching check-in as medical guidance, or a trend built on missing days presented as complete.

## Failure modes and recovery

- **Load jump:** training or targets increase faster than recovery allows. Recovery: gradual progression, rest days named in advance, pain/illness overrides the plan.
- **Missing-data trend:** gaps are silently treated as zeros or as success. Recovery: mark missing days as missing; trends state their coverage.
- **Shame spiral:** missed days trigger harsher messages and you stop replying. Recovery: shrink the action, change timing, restart small; ignoring texts is the signal to redesign.
- **Ignoring the caution above:** Do not set a window that encourages unsafe sleep restriction. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a wake routine tomo can nudge you through.
- [ ] Missing days are shown as missing, not filled in.
- [ ] The next step is small enough you would do it on a bad day.
- [ ] The read-back matches your inputs exactly: Target wake time and acceptable window.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Do not set a window that encourages unsafe sleep restriction.
- Health data is shared with groups only if you explicitly choose it, item by item.
- Medication reminders support your routine; they never change doses or timing on their own.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on reminders you set up, delivered by text (documented; SMS consent terms apply); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: medical accuracy of any coaching output is NOT VERIFIED; it is not medical advice. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
