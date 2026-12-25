---
name: immutability-refactor
description: "Use when: Shared mutable state causes action-at-a-distance bugs."
license: MIT
---

# Immutability Refactor

## When to use

Shared mutable state causes action-at-a-distance bugs.

## Inputs

Shared-state modules; mutation sites; concurrency model.

## Steps

1. Map writers and readers of each shared structure
2. Convert value objects to immutable with copy-on-write
3. Freeze/clone at module boundaries
4. Replace in-place mutation with derived copies in shared paths
5. Measure performance on largest structures

## Output

Immutable value flow, explicit update points.

## Quality checks

- External mutation impossible
- aliasing cases tested
- perf delta measured

## Limits

Do not immutable-ify large buffers without measurements.
