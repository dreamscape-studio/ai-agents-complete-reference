---
name: magic-numbers-removal
description: "Use when: Bare literals hide units, thresholds, and business meaning."
license: MIT
---

# Magic Numbers Removal

## When to use

Bare literals hide units, thresholds, and business meaning.

## Inputs

Source; domain docs; config conventions.

## Steps

1. Collect literals beyond 0/1/obvious bounds
2. Determine unit, source of truth, environment variance
3. Name constants by meaning+unit in owning module/config
4. Replace and check arithmetic for unit mismatches
5. Add lint/review guard against new magic values

## Output

Named constants, single source of truth per value.

## Quality checks

- Each literal traced to meaning
- env-varying values in config
- no behavior change

## Limits

Skip naming a one-off literal in an obvious formula.
