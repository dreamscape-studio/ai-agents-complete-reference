---
name: cross-field-validation
description: "Use when: Individually valid fields contradict each other in combination."
license: MIT
---

# Cross Field Validation

## When to use

Individually valid fields contradict each other in combination.

## Inputs

Record schema; business rules; examples of contradictions.

## Steps

1. List inter-field rules: dates order, status vs amounts, totals vs parts
2. Implement as explicit rule list with IDs
3. Measure violation rate per rule
4. Decide reject vs flag by downstream harm
5. Add rules to data contract with source team

## Output

Cross-field rule set with violation rates.

## Quality checks

- Rules enumerated with IDs
- rates measured
- harm-based handling

## Limits

Field-level validation alone misses impossible combinations.
