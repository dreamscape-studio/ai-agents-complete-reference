---
name: test-data-factory-design
description: "Use when: Hand-built fixtures break whenever schema evolves."
license: MIT
---

# Test Data Factory Design

## When to use

Hand-built fixtures break whenever schema evolves.

## Inputs

Domain models; fixtures; factory library.

## Steps

1. Factories with sensible defaults per core entity
2. Traits/overrides for variations tests need
3. Build graphs via factories, not shared globals
4. Keep factories out of production paths
5. Migrate most brittle fixtures first

## Output

Factories replacing brittle fixtures.

## Quality checks

- Schema change touches factories only
- tests state relevant fields
- no shared mutable fixtures

## Limits

Defaults must not hide fields production must supply.
