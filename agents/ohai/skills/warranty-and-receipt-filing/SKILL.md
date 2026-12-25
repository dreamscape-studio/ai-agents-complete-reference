---
name: warranty-and-receipt-filing
description: "Warranty And Receipt Filing skill."
---

# Warranty and receipt filing

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
The broken appliance's receipt is nowhere. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- Purchases with warranty length
- receipt photos

## Workflow
1. File receipt photo, purchase date and warranty end together
2. note the retailer's return window separately
3. set a reminder a month before warranty end to test the item
4. keep serial numbers with the file

## Ask Ohai
```text
Help me with: warranty and receipt filing. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
A claim-ready file for every big purchase. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
A receipt faded blank in a drawer.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.

## Worked example

Scenario: a week where Elena has two late pickups, a permission slip due Friday, and the usual chore rota collides with both. The job is warranty and receipt filing. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Purchases with warranty length — complete, including the awkward exceptions
- Receipt photos — the actual item for this run, not the category name
- Plus, stated up front: who is actually available each day, the hard deadlines, and which tasks may slip without harm.

Request: "Warranty and receipt filing. Constraints: who is actually available each day, the hard deadlines, and which tasks may slip without harm. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: A claim-ready file for every big purchase, produced for the Friday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — a receipt faded blank in a drawer.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A task is assigned to someone who never saw it, so it is discovered undone at the deadline.** Recovery: require the assignee to claim or confirm the task; unclaimed tasks escalate to a named adult, not to hope.
- **Two adults each assume the other handled a pickup or form.** Recovery: name one owner per item in the shared view; 'we' is not an owner.
- **The plan is fair on paper but loads the same person with every invisible coordination job.** Recovery: count coordination work in the rota review, not only visible chores.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a claim-ready file for every big purchase.
- [ ] The middle step was really done, not skipped: "set a reminder a month before warranty end to test the item".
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
