# Ollie Context Migration — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for migrating household context from Ollie into Orbits. Documented basis: Ollie context import. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

Ollie export or routines, preferences, members. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Paste into personal Bit chat** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Review saved details in What Bit knows** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Recreate events and lists manually** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Reconnect accounts deliberately** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

context carried over without false completeness. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Import does not recreate reminders, events, lists or connections; ZIP archives are excluded. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, save the household routines from this pasted context to private memory and list what you saved for review.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?
