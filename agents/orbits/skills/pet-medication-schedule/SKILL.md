# Pet Medication Schedule — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for scheduling medication doses across household members safely. Documented basis: pet medication reminders. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

medication, dose, times, duration, vet instructions. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Copy dose from vet label** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Assign each dose an owner** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Mark given immediately** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Escalate missed doses to a human** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

doses given once, by a named person. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Never let a reminder substitute for the vet's written instructions. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, schedule [medication] doses at [times] for [pet], one owner per dose, and flag missed doses.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?
