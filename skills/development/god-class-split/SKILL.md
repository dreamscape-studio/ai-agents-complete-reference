---
name: god-class-split
description: "Use when: One class owns unrelated responsibilities; changes risk distant features."
license: MIT
---

# God Class Split

## When to use

One class owns unrelated responsibilities; changes risk distant features.

## Inputs

Class; callers by feature; change history.

## Steps

1. Cluster methods/fields by data touched and callers
2. Name each cluster as a single-responsibility candidate
3. Extract cluster with fewest inbound dependencies first
4. Keep temporary delegating facade for gradual migration
5. Remove facade when callers use new classes

## Output

Focused classes with caller migration path.

## Quality checks

- One reason to change each
- no cycles introduced
- tests pass per step

## Limits

Do not split by size alone; cohesive large beats fragmented.
