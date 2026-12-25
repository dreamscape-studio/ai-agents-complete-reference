---
name: tomo-budget-screenshot-review
description: Budget screenshot review with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Budget screenshot review — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Using a bank-statement screenshot for budgeting conversation.

## What you provide
- A cropped screenshot with account numbers removed.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including a cropped screenshot with account numbers removed.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
Spending categories to discuss, not a financial plan.

## Guardrail
Crop identifiers first; tomo gives general support, not regulated advice.

## Worked example

Illustrative, not a transcript. Situation: a monthly budget renews or falls due on Thursday 21 January 2027 and the decision is keep, shrink or cancel. The skill's job here: Using a bank-statement screenshot for budgeting conversation.

- **Input you send Tomo:** "Budget screenshot review. I am giving you: A cropped screenshot with account numbers removed. Constraints: start/review date Thursday 21 January 2027, and use only the dates and amounts I volunteer, label estimates as estimates, and never make payments for me. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** Spending categories to discuss, not a financial plan. In this example that means a reminder log showing dates/amounts you volunteered, with misses recorded, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a confident balance or payoff date computed from numbers you never provided.

## Failure modes and recovery

- **Invented figures:** the agent fills gaps in your numbers with plausible estimates presented as fact. Recovery: only amounts/dates you volunteer are used; estimates are labelled estimates.
- **Reminder after the fact:** the check-in lands after the due date it was meant to protect. Recovery: reminders are set before due dates with enough lead time to act.
- **Screenshot overshare:** a bank screenshot exposes account numbers or unrelated balances. Recovery: crop/redact before sending; never share credentials or full account numbers.
- **Ignoring the caution above:** Crop identifiers first; tomo gives general support, not regulated advice. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: spending categories to discuss, not a financial plan.
- [ ] Every amount/date in the log matches what you volunteered.
- [ ] Reminders fire before due dates, tested once.
- [ ] The read-back matches your inputs exactly: A cropped screenshot with account numbers removed.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Crop identifiers first; tomo gives general support, not regulated advice.
- Never share account numbers, bank credentials or one-time codes for budgeting or payoff tracking.
- Money details stay out of group chats unless you explicitly choose to share them.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on watching videos, editing photos and photo-based logging such as food photos, bank screenshots and screen-time reports (documented examples); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
