# Home Vs You Visibility Triage — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for deciding whether each event, list, note and reminder belongs in shared Home or private You. Documented basis: shared Home and private You spaces. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

item, audience, sensitivity, surprise factor. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Classify sensitivity** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Name who truly needs it** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Create in You when unsure** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Move to Home only with owner consent** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

a visibility decision recorded on the item. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Never default health, money, work or surprise items to Home. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, before creating this, tell me who would see it in Home versus You and recommend the safer space: [item].
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?
