---
name: seasonal-wardrobe-swap
description: "Seasonal Wardrobe Swap skill."
---

# Seasonal wardrobe swap

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
Children outgrow clothes between seasons. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- Sizes now and next
- storage boxes
- school uniform needs

## Workflow
1. Try on before storing
2. label boxes by child, size and season
3. list gaps to buy before the season starts
4. pass on outgrown items promptly instead of storing them for nobody

## Ask Ohai
```text
Help me with: seasonal wardrobe swap. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
Wardrobes that fit the season and the child. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
Storing clothes the child will skip a size past.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.

## Worked example

Scenario: a week where Mei has two late pickups, a permission slip due Wednesday, and the usual chore rota collides with both. The job is seasonal wardrobe swap. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Sizes now and next — as it stands today, checked before sending
- Storage boxes — complete, including the awkward exceptions
- School uniform needs — the actual item for this run, not the category name
- Plus, stated up front: who is actually available each day, the hard deadlines, and which tasks may slip without harm.

Request: "Seasonal wardrobe swap. Constraints: who is actually available each day, the hard deadlines, and which tasks may slip without harm. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Wardrobes that fit the season and the child, produced for the Wednesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — storing clothes the child will skip a size past.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A task is assigned to someone who never saw it, so it is discovered undone at the deadline.** Recovery: require the assignee to claim or confirm the task; unclaimed tasks escalate to a named adult, not to hope.
- **Two adults each assume the other handled a pickup or form.** Recovery: name one owner per item in the shared view; 'we' is not an owner.
- **The plan is fair on paper but loads the same person with every invisible coordination job.** Recovery: count coordination work in the rota review, not only visible chores.

## Verification checklist

- [ ] The evidence this skill promises actually exists: wardrobes that fit the season and the child.
- [ ] The middle step was really done, not skipped: "list gaps to buy before the season starts".
- [ ] Every item has one named owner who has seen it.
- [ ] Deadlines shown match the school or provider source.
- [ ] No child's detail is visible to anyone outside the intended circle.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Children's routines, school names and pickup details are shared only with people who need them for the task.
- A child's or teenager's private information is not used as household coordination currency.
- Anyone added to the shared space is told what they can see before they are added.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Ohai capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
