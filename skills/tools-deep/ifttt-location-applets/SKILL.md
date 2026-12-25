---
name: ifttt-location-applets
description: "Use when: location-triggered applets with sensible radius settings."
license: MIT
---

# IFTTT Location Applets

Category: automation

## When to use

Reach for this skill when the work calls for location-triggered applets with sensible radius settings. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Trigger, inputs, outputs, and owner
- Test data that cannot harm live records
- Failure alert path and kill-switch plan

## Steps

1. Map trigger, inputs, outputs, owner, and failure alerts on paper before building.
2. Build the smallest end-to-end version of location-triggered applets with sensible radius settings using test data only.
3. Add guards: deduplication or idempotency keys, filters, and approval for irreversible actions.
4. Verify triggers fire once per arrival, not repeatedly, including one deliberate failure run.
5. Add run-history logging, a kill switch, and a note of whose credentials it uses.
6. Roll out to live data in stages and review the first runs manually.

## Outputs

- Working automation with test evidence
- Run log and failure alert
- Owner/credentials/kill-switch note

## Limits

- Credentials expire and owners leave; document and rotate them.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
