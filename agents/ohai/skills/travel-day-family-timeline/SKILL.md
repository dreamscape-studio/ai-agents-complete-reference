---
name: travel-day-family-timeline
description: "Travel Day Family Timeline skill."
---

# Travel day family timeline

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
A family trip starts with a 5 a.m. departure. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- Tickets and check-in times
- documents
- packing lists

## Workflow
1. Work backwards from departure: wake, leave, arrive, check in
2. assign document, medication and charger ownership by name
3. put snacks and entertainment in the hand-luggage list
4. add a home shutdown list: bins, locks, heating, pet cover

## Ask Ohai
```text
Help me with: travel day family timeline. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
A backwards timeline from wake-up to arrival. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
Planning forwards from wake-up and discovering the airport maths too late.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.

## Worked example

Scenario: a Tuesday outing for four people, a USD 210 ceiling, and one guest who cannot arrive before 14:00. The job is travel day family timeline. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Tickets and check-in times — as it stands today, checked before sending
- Documents — complete, including the awkward exceptions
- Packing lists — the actual item for this run, not the category name
- Plus, stated up front: party size, arrival window, dietary or access needs, and the cancellation terms you will accept.

Request: "Travel day family timeline. Constraints: party size, arrival window, dietary or access needs, and the cancellation terms you will accept. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: A backwards timeline from wake-up to arrival, produced for the Tuesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — planning forwards from wake-up and discovering the airport maths too late.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The option chosen fits the headline price but not the total once fees, taxes or a minimum spend are added.** Recovery: require the all-in total before approval and reject any option quoted without it.
- **Times are quoted in the venue's or another city's time zone, so the plan is an hour wrong on the day.** Recovery: restate every time with its time zone and convert once, in writing, before confirming.
- **A booking is 'confirmed' in chat but no confirmation code or email exists.** Recovery: treat it as unbooked until the confirmation artefact is in your hands; rebook or fall back to the named alternative.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a backwards timeline from wake-up to arrival.
- [ ] The middle step was really done, not skipped: "put snacks and entertainment in the hand-luggage list".
- [ ] The all-in total, including fees, is at or under the stated ceiling.
- [ ] Date, start time and time zone match what the group agreed.
- [ ] A confirmation code or email exists outside the chat.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- No non-refundable booking is approved from a summary alone; cancellation terms must be visible first.
- Guest details (names, phone numbers, dietary or medical notes) are shared with a venue only as far as the booking requires.
- A plan that depends on one person's arrival keeps a named fallback, so a delay does not strand the group.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Ohai capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
