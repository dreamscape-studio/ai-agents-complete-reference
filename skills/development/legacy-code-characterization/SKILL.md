---
name: legacy-code-characterization
description: "Use when: Untested legacy code must change; current behavior unknown."
license: MIT
---

# Legacy Code Characterization

## When to use

Untested legacy code must change; current behavior unknown.

## Inputs

Legacy module; production inputs/outputs; change request.

## Steps

1. Observe real inputs/outputs from logs or staging mirror
2. Write characterization tests pinning current behavior incl. quirks
3. Mark quirks load-bearing for downstream consumers
4. Make smallest change inside pinned behavior
5. Explain every intentional behavior difference

## Output

Pinned behavior tests plus minimal safe change.

## Quality checks

- Quirks documented
- diff small
- differences intentional and listed

## Limits

Characterization describes what is, not what should be.
