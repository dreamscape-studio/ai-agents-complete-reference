---
name: babysitter-handover-brief
description: "Babysitter Handover Brief skill."
---

# Babysitter handover brief

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
A sitter needs everything without a phone call. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- Bedtime routine
- allergies and medication
- emergency contacts
- house rules

## Workflow
1. Write the brief in the order the evening runs: arrival, dinner, bath, bed, what to do if they wake
2. put emergency numbers and the nearest neighbour at the top
3. state screen and snack rules plainly
4. agree how the sitter reports back and when to call you

## Ask Ohai
```text
Help me with: babysitter handover brief. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
A one-page evening brief a new sitter can follow. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
Burying the allergy information under the Wi-Fi password.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.

## Worked example

Scenario: a Monday dinner for six where one child has a nut allergy and one adult avoids dairy, cooked from what is already in the pantry. The job is babysitter handover brief. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Bedtime routine — named concretely, with dates or versions where they exist
- Allergies and medication — as it stands today, checked before sending
- Emergency contacts — complete, including the awkward exceptions
- House rules — the actual item for this run, not the category name
- Plus, stated up front: the allergy list exactly as the person states it, what is already at home, and the time cooking can start.

Request: "Babysitter handover brief. Constraints: the allergy list exactly as the person states it, what is already at home, and the time cooking can start. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: A one-page evening brief a new sitter can follow, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — burying the allergy information under the Wi-Fi password.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A sauce, stock or marinade hides the allergen the headline ingredients avoided.** Recovery: check labels of every prepared ingredient, not just fresh ones, and swap the item rather than risking 'probably fine'.
- **The plan is nutritionally fine but impossible in the time or equipment available.** Recovery: state the hard time limit up front and require the plan to show start-to-table timing.
- **Leftovers are planned into a second meal past their safe storage window.** Recovery: date leftovers when cooked and drop any reuse that crosses the safe window.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a one-page evening brief a new sitter can follow.
- [ ] The middle step was really done, not skipped: "state screen and snack rules plainly".
- [ ] Every dish and sauce was checked against the allergy list, labels included.
- [ ] Cross-contact steps (boards, utensils, serving spoons) are named.
- [ ] The plan fits the stated time, budget and equipment.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Allergy decisions are never guessed: when a label or ingredient is uncertain, ask the person or leave it out.
- Health details shared for meal planning stay inside the household and are not pasted into external services.
- This skill plans food; it does not diagnose, and symptoms or medication questions go to a clinician.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Ohai capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
