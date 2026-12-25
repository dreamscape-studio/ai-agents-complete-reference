# Shared Calendar Conflict Resolution — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for resolving double-bookings across Apple, Google and Outlook calendars. Documented basis: calendar sync and conflict detection. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

both events, attendees, travel time, priority rule. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Identify who must attend each** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Check travel and pickup chains** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Choose winner by agreed rule** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Message affected people yourself or approve a draft** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

one surviving plan with owners notified. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Bit detects conflicts; the household decides priority. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, show today's conflicts with attendees and travel gaps, and propose resolutions without moving anything.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?
