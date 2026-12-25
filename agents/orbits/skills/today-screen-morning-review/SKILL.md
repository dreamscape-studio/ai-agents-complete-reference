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
