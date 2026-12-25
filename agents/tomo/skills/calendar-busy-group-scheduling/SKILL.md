---
name: tomo-calendar-busy-group-scheduling
description: Group scheduling with busy times only with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Group scheduling with busy times only — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Finding a group time when google calendar is connected.

## What you provide
- Candidate windows from the group.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including candidate windows from the group.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
Busy/free overlap without event details.

## Guardrail
Privacy policy says only busy times are shared with the group, not event details.

## Worked example

Illustrative, not a transcript. Situation: a recurring slot with three colleagues in two time zones keeps drifting and two versions now exist for Tuesday 12 January 2027. The skill's job here: Finding a group time when google calendar is connected.

- **Input you send Tomo:** "Group scheduling with busy times only. I am giving you: Candidate windows from the group. Constraints: deadline Tuesday 12 January 2027, and do not move or shorten any existing commitment without asking me first. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** Busy/free overlap without event details. In this example that means a calendar event with attendees, time zone and location/link that all parties can see, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** an invite at the right clock time in the wrong time zone, discovered on the day.

## Failure modes and recovery

- **Buffer erosion:** back-to-back bookings leave no travel or preparation time. Recovery: state hard exclusions and buffers as constraints, not preferences.
- **Deadline silence:** nothing is heard until the deadline itself. Recovery: schedule the bad-news checkpoint early enough to still act.
- **Silent move:** an existing commitment involving other people is moved to make room. Recovery: conflicts are reported, never resolved by moving others without asking.
- **Ignoring the caution above:** Privacy policy says only busy times are shared with the group, not event details. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: busy/free overlap without event details.
- [ ] Every attendee received the same version; there is exactly one live invite.
- [ ] The event shows the correct date, time zone, attendees and location/link in the calendar itself.
- [ ] The read-back matches your inputs exactly: Candidate windows from the group.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Privacy policy says only busy times are shared with the group, not event details.
- Do not accept or decline invitations in someone else's name without their explicit instruction.
- Quiet hours bind outbound scheduling messages too, not just reminders to you.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on group chats it can join or start at your request, with replies visible to all participants (documented in terms/privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.
