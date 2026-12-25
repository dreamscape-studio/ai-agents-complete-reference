---
name: today-screen-morning-review
description: "Today Screen Morning Review skill."
---

# Today Screen Morning Review — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for turning the morning Today view into decisions before the household disperses. Documented basis: Today screen and daily briefing. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

briefing time, departures, conflicts, overdue items. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Read conflicts first** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Assign each loose end one owner** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Confirm meals and pickups** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Close yesterday's overdue items explicitly** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

a five-line morning decision list. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

A briefing read after departure is a report, not coordination. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, brief me on today: conflicts, pickups, chores, meals, bills and deliveries, with one owner per loose end.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Karim asks Orbits (Bit) to handle turning the morning Today view into decisions before the household disperses, supplying briefing time, departures, conflicts, overdue items. Concretely that means household members and owners by name, the rooms/items in scope, due dates around 2027-02-26, and what stays private (You) versus shared (Home). The agent works read-only/draft-only first and returns an owned, dated list/plan where each item has one named owner, a due date and the right visibility, plus overdue items surfaced separately. Mid-run, the step "Assign each loose end one owner — do this in Orbits/Bit and confirm the result in the app before moving on" is where Karim checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with a five-line morning decision list, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **An item is assigned to 'the household' with no single owner, so nobody does it.** Recovery: reassign to one named person with a date, and put the unowned remainder in an explicit unassigned list. Record the correction against this skill's inputs (briefing time, departures, conflicts, overdue items) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of turning the morning Today view into decisions before the household disperses, not the whole task, and compare against the first result.
- **A private item (health, money, a surprise) lands in the shared space and is visible to everyone invited.** Recovery: move it back to private immediately, check who could have seen it, and tighten the default visibility for that category. Note it in the run log beside a five-line morning decision list, with the date it was caught.
- **A recurring item keeps regenerating after it was completed or cancelled once.** Recovery: distinguish completing one occurrence from ending the series, and confirm which you meant before the next cycle. Then re-check the promised evidence (a five-line morning decision list) before closing the run.
- **Known limit bites: A briefing read after departure is a report, not coordination.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — a five-line morning decision list — checked against the source records, not the agent's summary.
- [ ] Each item shows owner, date and visibility, and shared items contain nothing private.
- [ ] Overdue items are listed with how long they have been waiting, not silently rolled forward.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Children and guests get only the visibility their role needs; account-holder responsibility for invited members stays with you (in this skill: briefing time, departures, conflicts, overdue items).
- Alarm codes, full card numbers and government IDs never go into shared records, notes or chat — applied here to turning the morning Today view into decisions before the household disperses.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in turning the morning Today view into decisions before the household disperses; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: the shared Home calendar synced with Apple/Google/Outlook calendars, conflict detection, chores with owners and overdue view, and the daily briefing (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
