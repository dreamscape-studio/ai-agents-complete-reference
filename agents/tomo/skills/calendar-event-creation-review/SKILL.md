---
name: tomo-calendar-event-creation-review
description: Calendar event creation review with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Calendar event creation review — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Checking an event tomo creates or updates for a group.

## What you provide
- Title, attendees, place, and duration.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including title, attendees, place, and duration.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A confirmed event summary to verify.

## Guardrail
Verify time zone and attendees before relying on the event.

## Worked example

Illustrative, not a transcript. Situation: your manager can only meet on Tuesday 12 January 2027, and the invite must state the time zone explicitly. The skill's job here: Checking an event tomo creates or updates for a group.

- **Input you send Tomo:** "Calendar event creation review. I am giving you: Title, attendees, place, and duration. Constraints: deadline Tuesday 12 January 2027, and do not move or shorten any existing commitment without asking me first. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A confirmed event summary to verify. In this example that means a calendar event with attendees, time zone and location/link that all parties can see, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** an invite at the right clock time in the wrong time zone, discovered on the day.

## Failure modes and recovery

- **Deadline silence:** nothing is heard until the deadline itself. Recovery: schedule the bad-news checkpoint early enough to still act.
- **Silent move:** an existing commitment involving other people is moved to make room. Recovery: conflicts are reported, never resolved by moving others without asking.
- **Duplicate events:** the same meeting exists twice with different attendees. Recovery: search before creating, and cancel the stale copy explicitly.
- **Ignoring the caution above:** Verify time zone and attendees before relying on the event. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a confirmed event summary to verify.
- [ ] The event shows the correct date, time zone, attendees and location/link in the calendar itself.
- [ ] No existing commitment was moved or shortened to fit it.
- [ ] The read-back matches your inputs exactly: Title, attendees, place, and duration.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Verify time zone and attendees before relying on the event.
- Calendar details of other people (titles, locations) are not shared beyond what scheduling needs; busy/free is enough.
- Do not accept or decline invitations in someone else's name without their explicit instruction.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on Google Calendar connection, busy-time checks for group scheduling (busy times only, not event details) and event creation/update (documented in the privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
