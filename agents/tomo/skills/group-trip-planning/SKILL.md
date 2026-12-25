---
name: tomo-group-trip-planning
description: Group trip planning with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Group trip planning — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Coordinating a trip in a group chat.

## What you provide
- Dates, budget ceiling, and must-do items.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including dates, budget ceiling, and must-do items.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A shortlist and a decision deadline.

## Guardrail
Do not share passport, payment, or location details in the group.

## Worked example

Illustrative, not a transcript. Situation: you need a booking with an airline desk for 4 people on Monday 18 January 2027, quoted at $42.50 including fees. The skill's job here: Coordinating a trip in a group chat.

- **Input you send Tomo:** "Group trip planning. I am giving you: Dates, budget ceiling, and must-do items. Constraints: deadline Monday 18 January 2027, and produce a shortlist and decision deadline only; I book and pay myself. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A shortlist and a decision deadline. In this example that means a confirmation number plus the cancellation deadline, checkable with an airline desk directly, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** "Booked!" with no confirmation number, no time zone and no cancellation terms.

## Failure modes and recovery

- **Time-zone slip:** the booking is made for Monday 18 January 2027 in the venue's time zone, not yours, shifting it by hours. Recovery: state the time zone in the approval and read it back from the confirmation.
- **Non-refundable surprise:** the cheaper rate cannot be changed or cancelled. Recovery: compare cancellation terms before approving price, and record the deadline where you will see it.
- **Waitlist auto-accept:** a waitlist offer outside your stated alternatives is accepted while you are offline. Recovery: pre-state acceptable alternatives and a ceiling; anything outside them waits for you.
- **Ignoring the caution above:** Do not share passport, payment, or location details in the group. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a shortlist and a decision deadline.
- [ ] The total charged equals the approved $42.50, fees included.
- [ ] Confirmation number, date, time zone and party size on the venue's own record match your approval.
- [ ] The read-back matches your inputs exactly: Dates, budget ceiling, and must-do items.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Do not share passport, payment, or location details in the group.
- Accessibility, interpreter or medical needs are shared with the venue in functional terms only, not as a diagnosis.
- A booking that commits other people needs their agreement first, not after the confirmation arrives.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on group chats it can join or start at your request, with replies visible to all participants (documented in terms/privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: booking travel, shopping and payments on your behalf are NOT VERIFIED as current features; this skill is planning, shortlists and reminders only. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
