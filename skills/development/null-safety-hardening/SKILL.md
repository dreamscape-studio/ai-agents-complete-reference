---
name: null-safety-hardening
description: "Use when: Null/undefined crashes paths assuming data always present."
license: MIT
---

# Null Safety Hardening

## When to use

Null/undefined crashes paths assuming data always present.

## Inputs

Crash reports; type definitions; feeding data sources.

## Steps

1. Trace each crash value to where null entered
2. At boundary decide: reject, default, or model absence in type
3. Push checks to boundary so inner code trusts inputs
4. Replace scattered defensive checks with one validation point
5. Test null/empty/missing variants at boundary

## Output

Boundary validation; inner code free of redundant checks.

## Quality checks

- Reproductions handled deliberately
- types express optionality
- absence not silently defaulted

## Limits

Never default null to zero/empty when absence carries meaning.
