# What Bit Knows Memory Audit — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for auditing saved household memory for accuracy and over-sharing. Documented basis: What Bit knows in Settings. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

saved routines, preferences, member details. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Review each saved item** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Edit wrong facts** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Remove over-personal items** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Repeat monthly and after member changes** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

memory the household recognises as true. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Inferred facts deserve extra suspicion. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, summarise what you remember about us, separating what I told you from what you inferred.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?
