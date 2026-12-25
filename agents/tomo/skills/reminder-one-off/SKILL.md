---
name: tomo-reminder-one-off
description: One-off reminder phrasing with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# One-off reminder phrasing — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
A single reminder that fires once.

## What you provide
- Task, date, time, and time zone.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including task, date, time, and time zone.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
An unambiguous reminder request.

## Guardrail
State the time zone when travelling.

## Worked example

Illustrative, not a transcript. Situation: a recurring slot with your manager keeps drifting and two versions now exist for Thursday 21 January 2027. The skill's job here: A single reminder that fires once.

- **Input you send Tomo:** "One-off reminder phrasing. I am giving you: Task, date, time, and time zone. Constraints: deadline Thursday 21 January 2027, and do not move or shorten any existing commitment without asking me first. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** An unambiguous reminder request. In this example that means a written read-back of the agreed window before invites are sent, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** an invite at the right clock time in the wrong time zone, discovered on the day.

## Failure modes and recovery

- **Silent move:** an existing commitment involving other people is moved to make room. Recovery: conflicts are reported, never resolved by moving others without asking.
- **Duplicate events:** the same meeting exists twice with different attendees. Recovery: search before creating, and cancel the stale copy explicitly.
- **Buffer erosion:** back-to-back bookings leave no travel or preparation time. Recovery: state hard exclusions and buffers as constraints, not preferences.
- **Ignoring the caution above:** State the time zone when travelling. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: an unambiguous reminder request.
- [ ] The event shows the correct date, time zone, attendees and location/link in the calendar itself.
- [ ] No existing commitment was moved or shortened to fit it.
- [ ] The read-back matches your inputs exactly: Task, date, time, and time zone.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- State the time zone when travelling.
- Calendar details of other people (titles, locations) are not shared beyond what scheduling needs; busy/free is enough.
- Do not accept or decline invitations in someone else's name without their explicit instruction.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on reminders you set up, delivered by text (documented; SMS consent terms apply); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
