---
name: tomo-travel-day-reminders
description: Travel day reminders with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Travel day reminders — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Reminders across a travel day.

## What you provide
- Departure, check-in, and arrival times with zones.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including departure, check-in, and arrival times with zones.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A timed reminder chain.

## Guardrail
Verify flight and gate details with the airline, not the assistant.

## Worked example

Illustrative, not a transcript. Situation: you need a booking with a neighbourhood restaurant for 5 people on Friday 8 January 2027, quoted at $260 including fees. The skill's job here: Reminders across a travel day.

- **Input you send Tomo:** "Travel day reminders. I am giving you: Departure, check-in, and arrival times with zones. Constraints: deadline Friday 8 January 2027, and produce a shortlist and decision deadline only; I book and pay myself. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A timed reminder chain. In this example that means a written confirmation naming date, time zone, party size and total, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** "Booked!" with no confirmation number, no time zone and no cancellation terms.

## Failure modes and recovery

- **Non-refundable surprise:** the cheaper rate cannot be changed or cancelled. Recovery: compare cancellation terms before approving price, and record the deadline where you will see it.
- **Waitlist auto-accept:** a waitlist offer outside your stated alternatives is accepted while you are offline. Recovery: pre-state acceptable alternatives and a ceiling; anything outside them waits for you.
- **Name mismatch:** the reservation is under a name the venue will not match to your ID. Recovery: confirm the exact name on the booking before the day, not at the door.
- **Ignoring the caution above:** Verify flight and gate details with the airline, not the assistant. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a timed reminder chain.
- [ ] The cancellation deadline is in your calendar with a reminder before it.
- [ ] The total charged equals the approved $260, fees included.
- [ ] The read-back matches your inputs exactly: Departure, check-in, and arrival times with zones.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Verify flight and gate details with the airline, not the assistant.
- Accessibility, interpreter or medical needs are shared with the venue in functional terms only, not as a diagnosis.
- A booking that commits other people needs their agreement first, not after the confirmation arrives.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on reminders you set up, delivered by text (documented; SMS consent terms apply); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: booking travel, shopping and payments on your behalf are NOT VERIFIED as current features; this skill is planning, shortlists and reminders only. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
