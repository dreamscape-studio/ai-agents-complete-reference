---
name: laundry-cycle-coordination
description: "Laundry Cycle Coordination skill."
---

# Laundry cycle coordination

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
PE kit is always in the wash on PE day. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- Kit days
- machine capacity
- drying space

## Workflow
1. Anchor washes to kit and uniform needs, not to when the basket overflows
2. assign wash, dry, fold and put-away as separate steps with owners
3. keep a spare kit set for emergencies
4. note delicates and school-logo items that cannot tumble dry

## Ask Ohai
```text
Help me with: laundry cycle coordination. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
Kit ready on the right mornings. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
Washing everything Sunday night and drying nothing by Monday.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.

## Worked example

Scenario: a week where Jonas has two late pickups, a permission slip due Tuesday, and the usual chore rota collides with both. The job is laundry cycle coordination. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Kit days — as it stands today, checked before sending
- Machine capacity — complete, including the awkward exceptions
- Drying space — the actual item for this run, not the category name
- Plus, stated up front: who is actually available each day, the hard deadlines, and which tasks may slip without harm.

Request: "Laundry cycle coordination. Constraints: who is actually available each day, the hard deadlines, and which tasks may slip without harm. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Kit ready on the right mornings, produced for the Tuesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — washing everything Sunday night and drying nothing by Monday.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A task is assigned to someone who never saw it, so it is discovered undone at the deadline.** Recovery: require the assignee to claim or confirm the task; unclaimed tasks escalate to a named adult, not to hope.
- **Two adults each assume the other handled a pickup or form.** Recovery: name one owner per item in the shared view; 'we' is not an owner.
- **The plan is fair on paper but loads the same person with every invisible coordination job.** Recovery: count coordination work in the rota review, not only visible chores.

## Verification checklist

- [ ] The evidence this skill promises actually exists: kit ready on the right mornings.
- [ ] The middle step was really done, not skipped: "keep a spare kit set for emergencies".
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
