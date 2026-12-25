# Bill Email To Reminder — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for turning bill emails into due-date reminders without delegating payment. Documented basis: email intelligence for bills. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

biller, amount, due date, autopay status. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Verify amount and due date** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Mark autopay or manual** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Assign payer** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Set reminder before due date** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

a bill queue with owners and dates. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Reminder is not payment; never share bank credentials in chat. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, propose reminders for bills found in email, showing amount, due date and autopay clues. Do not pay anything.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?
