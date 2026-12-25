---
name: tomo-debt-payoff-accountability
description: Debt payoff accountability with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Debt payoff accountability — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Staying consistent with a payoff plan you chose.

## What you provide
- Payment dates and amounts you volunteer.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including payment dates and amounts you volunteer.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
Reminders before due dates.

## Guardrail
Do not share account numbers or credentials.

## Worked example

Illustrative, not a transcript. Situation: you review a payoff plan after 8 weeks and the numbers you volunteered do not match the trend shown. The skill's job here: Staying consistent with a payoff plan you chose.

- **Input you send Tomo:** "Debt payoff accountability. I am giving you: Payment dates and amounts you volunteer. Constraints: start/review date Friday 8 January 2027, and use only the dates and amounts I volunteer, label estimates as estimates, and never make payments for me. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** Reminders before due dates. In this example that means a tally/trend note separating your reported numbers from estimates, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a confident balance or payoff date computed from numbers you never provided.

## Failure modes and recovery

- **Advice drift:** accountability slides into financial advice about what you should pay or buy. Recovery: the agent tracks and reminds; decisions and advice stay yours or a qualified adviser.
- **Invented figures:** the agent fills gaps in your numbers with plausible estimates presented as fact. Recovery: only amounts/dates you volunteer are used; estimates are labelled estimates.
- **Reminder after the fact:** the check-in lands after the due date it was meant to protect. Recovery: reminders are set before due dates with enough lead time to act.
- **Ignoring the caution above:** Do not share account numbers or credentials. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: reminders before due dates.
- [ ] Every amount/date in the log matches what you volunteered.
- [ ] Reminders fire before due dates, tested once.
- [ ] The read-back matches your inputs exactly: Payment dates and amounts you volunteer.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Do not share account numbers or credentials.
- Payments themselves are yours to make: booking, shopping and payments by the agent are NOT VERIFIED features.
- Never share account numbers, bank credentials or one-time codes for budgeting or payoff tracking.
- A group chat is not private: Tomo receives everything in it and replies are visible to all participants.

## Capability grounding

This skill relies on text-first chat with goal memory and proactive check-ins about habits and progress (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
