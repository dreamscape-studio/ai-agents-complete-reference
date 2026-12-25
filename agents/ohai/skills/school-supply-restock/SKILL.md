---
name: school-supply-restock
description: "School Supply Restock skill."
---

# School supply restock

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
Pens, glue and PE kit keep vanishing. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- School kit list
- what each child reported missing
- budget ceiling

## Workflow
1. Consolidate requests from all children into one list grouped by shop
2. separate urgent (needed tomorrow) from stock-up items
3. check drawers at home before buying duplicates
4. keep the receipt photo with the list for returns

## Ask Ohai
```text
Help me with: school supply restock. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
One grouped shopping list with urgent items first. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
Buying a full new set when half of it is under a bed.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.

## Worked example

Scenario: a weekly shop with a EUR 9.99 ceiling, two items that must be the exact brand, and a list Sam edited twice. The job is school supply restock. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- School kit list — named concretely, with dates or versions where they exist
- What each child reported missing — as it stands today, checked before sending
- Budget ceiling — complete, including the awkward exceptions
- Plus, stated up front: the final list version, acceptable substitutions, and the hard spend ceiling including fees.

Request: "School supply restock. Constraints: the final list version, acceptable substitutions, and the hard spend ceiling including fees. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: One grouped shopping list with urgent items first, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — buying a full new set when half of it is under a bed.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **Substitutions quietly replace allergy-safe or exact-brand items with lookalikes.** Recovery: mark no-substitute items explicitly and review the substitution list before checkout.
- **The basket total is under ceiling but delivery and service fees push it over.** Recovery: judge the order on the final charged total, fees included, before approving.
- **An old list version is ordered, duplicating what is already at home.** Recovery: pin the list by its last-edited time and confirm the agent is reading that version.

## Verification checklist

- [ ] The evidence this skill promises actually exists: one grouped shopping list with urgent items first.
- [ ] The middle step was really done, not skipped: "check drawers at home before buying duplicates".
- [ ] The ordered list is the final version you approved.
- [ ] No-substitute items were not substituted.
- [ ] The charged total, fees included, is within ceiling.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Checkout is a payment: the final total and recipient store are approved by you, every time.
- Saved payment methods are used only within the ceiling you set for this order.
- Household consumption details are not shared beyond what the order itself requires.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ohai capability: extracting events, tasks and reminders from texts, forwarded email, screenshots, PDFs and photos, including school/sports updates (see [capabilities](../../capabilities.md)). The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
