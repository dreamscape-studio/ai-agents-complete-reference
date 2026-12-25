---
name: exam-week-household-plan
description: "Exam Week Household Plan skill."
---

# Exam week household plan

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
Exams or assessments dominate the week. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- Exam timetable
- normal chores and clubs
- sleep targets

## Workflow
1. Freeze non-essential chores and visitors
2. move revision into short blocks with breaks and a hard stop
3. plan easy dinners and early lights-out
4. put exam start times, rooms and required kit on the shared calendar

## Ask Ohai
```text
Help me with: exam week household plan. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
A calmer week plan protecting sleep, food and start times. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
Adding extra revision the night before instead of protecting sleep.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.

## Worked example

Scenario: a Thursday 17:45 meeting with Tom that collides with a recurring block, in a week where two calendars disagree. The job is exam week household plan. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Exam timetable — the actual item for this run, not the category name
- Normal chores and clubs — named concretely, with dates or versions where they exist
- Sleep targets — as it stands today, checked before sending
- Plus, stated up front: the time zone every time is stated in, who must attend, and what may be moved without asking.

Request: "Exam week household plan. Constraints: the time zone every time is stated in, who must attend, and what may be moved without asking. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: A calmer week plan protecting sleep, food and start times, produced for the Thursday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — adding extra revision the night before instead of protecting sleep.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The event is created in the wrong time zone or on the wrong calendar, so invitees see a different time.** Recovery: read back the stored event with its zone and calendar name, fix it, and re-send the invitation rather than assuming invitees saw the correction.
- **Moving one occurrence silently moves the whole recurring series.** Recovery: state 'this occurrence only' or 'the series' explicitly and verify a later occurrence is unchanged afterwards.
- **A conflict is resolved by deleting the event other people rely on.** Recovery: restore it, and resolve by moving your own block or asking the owner; deletions of shared events need the owner's yes.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a calmer week plan protecting sleep, food and start times.
- [ ] The middle step was really done, not skipped: "plan easy dinners and early lights-out".
- [ ] The stored event shows the agreed date, time, zone and calendar.
- [ ] The attendee list matches who was actually invited.
- [ ] A neighbouring occurrence of any recurring series is untouched unless intended.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Deleting or moving an event with other attendees requires explicit approval naming those attendees.
- Private event titles and notes are not exposed to a shared or work calendar to make scheduling easier.
- Holds and tentative blocks are labelled as such so nobody treats them as commitments.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Ohai capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
