---
name: tomo-savings-goal-milestones
description: Savings goal milestones with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Savings goal milestones — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Breaking a savings goal into milestones.

## What you provide
- Target, deadline, and income rhythm.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including target, deadline, and income rhythm.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
Milestones tomo can celebrate in check-ins.

## Guardrail
General accountability only, not regulated financial advice.

## Worked example

Illustrative, not a transcript. Situation: you review a savings target after 12 weeks and the numbers you volunteered do not match the trend shown. The skill's job here: Breaking a savings goal into milestones.

- **Input you send Tomo:** "Savings goal milestones. I am giving you: Target, deadline, and income rhythm. Constraints: start/review date Monday 18 January 2027, and use only the dates and amounts I volunteer, label estimates as estimates, and never make payments for me. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** Milestones tomo can celebrate in check-ins. In this example that means a tally/trend note separating your reported numbers from estimates, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a confident balance or payoff date computed from numbers you never provided.

## Failure modes and recovery

- **Reminder after the fact:** the check-in lands after the due date it was meant to protect. Recovery: reminders are set before due dates with enough lead time to act.
- **Screenshot overshare:** a bank screenshot exposes account numbers or unrelated balances. Recovery: crop/redact before sending; never share credentials or full account numbers.
- **Advice drift:** accountability slides into financial advice about what you should pay or buy. Recovery: the agent tracks and reminds; decisions and advice stay yours or a qualified adviser.
- **Ignoring the caution above:** General accountability only, not regulated financial advice. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: milestones tomo can celebrate in check-ins.
- [ ] Every amount/date in the log matches what you volunteered.
- [ ] Reminders fire before due dates, tested once.
- [ ] The read-back matches your inputs exactly: Target, deadline, and income rhythm.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- General accountability only, not regulated financial advice.
- Payments themselves are yours to make: booking, shopping and payments by the agent are NOT VERIFIED features.
- Never share account numbers, bank credentials or one-time codes for budgeting or payoff tracking.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on generated trackers in the companion app (workout trackers, budgets, habit streaks, meal logs, savings goals) that adapt over time (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
