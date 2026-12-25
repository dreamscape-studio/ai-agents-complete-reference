---
name: type-safety-tightening
description: "Use when: Loose types let invalid shapes travel far before failing."
license: MIT
---

# Type Safety Tightening

## When to use

Loose types let invalid shapes travel far before failing.

## Inputs

Type config; loosest modules; validation points.

## Steps

1. Rank any/untyped uses by distance bad data can travel
2. Type domain objects starting at API boundaries
3. Replace stringly-typed states with unions/enums
4. Enable stricter flags module by module
5. Validate external data at runtime; types vanish there

## Output

Typed boundaries; stricter settings per module.

## Quality checks

- Strict flags on without suppression pile-up
- payloads validated
- no new any

## Limits

Internal inference is fine where already precise.
