# HVAC Quote Comparison — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for comparing HVAC repair or replacement quotes on equal terms. Documented basis: service quote collection. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

system age, fault, quotes, warranty, efficiency. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Define identical scope for all** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Separate repair versus replace** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Compare warranty and exclusions** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Check deposit terms** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

a quote comparison a household can decide on. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Large deposits and financing need independent scrutiny. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, compare these HVAC quotes in a table: price, scope, warranty, exclusions, earliest date, deposit.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?
