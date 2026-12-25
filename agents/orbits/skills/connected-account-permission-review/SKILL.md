# Connected Account Permission Review — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for reviewing Apple, Google and Microsoft connections and their purpose. Documented basis: connected email and calendar accounts. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

accounts, purposes, last review, disconnect route. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **List each connection** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **State purpose in one line** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Disconnect unused accounts** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Record review date** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

connections that each earn their access. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Disconnecting an account is not deleting your Orbits account. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, summarise which accounts are connected and what each is used for, so I can prune them.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?
