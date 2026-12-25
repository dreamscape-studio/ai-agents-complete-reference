# Subscription And Membership Review — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for checking what you actually pay for Orbits and whether it earns it. Documented basis: membership and free-offer terms. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

signup offer, membership price/period, renewal date, value. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Screenshot offer terms** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Calendar trial and renewal dates** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Compare value monthly** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Cancel via store if not earning** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

no surprise renewals. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Homepage free wording and App Store subscription wording conflict; your checkout terms govern. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, summarise our membership status and renewal details as shown in the app, so I can verify them in the store.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?
