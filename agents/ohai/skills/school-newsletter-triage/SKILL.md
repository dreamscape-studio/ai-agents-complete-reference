# School newsletter triage

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
A newsletter, PDF or photo lands in your inbox. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- Forwarded newsletter
- child name and class
- term dates already on the calendar

## Workflow
1. Extract every dated item with its source line
2. separate must-act items (slips, payments, costumes) from information-only items
3. create calendar entries only for dated items and tasks only for actions
4. flag any date that clashes with an existing family event

## Ask Ohai
```text
Help me with: school newsletter triage. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
A dated list split into Act / Note / Clash, each traceable to a line in the newsletter. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
Treating a vague 'next Friday' as a firm date; ask Ohai to quote the wording and mark the entry tentative.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.
