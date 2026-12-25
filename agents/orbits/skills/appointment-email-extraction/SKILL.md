# Appointment Email Extraction — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for extracting dentist, clinic and service appointments into the calendar. Documented basis: email intelligence for appointments. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

confirmation emails, location, preparation notes. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Check date, time and location** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Add travel buffer** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Assign accompanying adult** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Keep medical detail private** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

appointments with travel and owner. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Orbits is not a medical provider; verify clinical instructions from source. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, propose events for appointment emails, with location and travel time, keeping details in You unless I say Home.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?
