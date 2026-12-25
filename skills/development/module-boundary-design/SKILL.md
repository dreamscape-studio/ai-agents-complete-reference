---
name: module-boundary-design
description: "Use when: Modules leak internals; changes ripple unpredictably."
license: MIT
---

# Module Boundary Design

## When to use

Modules leak internals; changes ripple unpredictably.

## Inputs

Module map; dependency graph; change history.

## Steps

1. Draw dependency graph; find cycles and god modules
2. Define public API per module; hide internals
3. Invert dependencies toward stable abstractions
4. Enforce boundaries with lint/architecture tests
5. Migrate one cycle at a time

## Output

Boundary design enforced by automated checks.

## Quality checks

- Cycles eliminated or justified
- public APIs explicit
- enforcement in CI

## Limits

Boundaries documented but unenforced decay immediately.
