---
name: mutation-testing-setup
description: "Use when: Tests pass even when logic breaks; suite quality unmeasured."
license: MIT
---

# Mutation Testing Setup

## When to use

Tests pass even when logic breaks; suite quality unmeasured.

## Inputs

Suite; mutation tool; runtime budget.

## Steps

1. Run on one critical module to calibrate cost
2. Review surviving mutants as unpinned behaviors
3. Strengthen assertions for meaningful survivors
4. Note equivalent mutants instead of contorting tests
5. Set sampled mutation threshold for critical modules in CI

## Output

Mutation baseline; strengthened assertions.

## Quality checks

- Survivors reviewed individually
- score on critical code
- budget respected

## Limits

No full mutation run per commit if it takes hours.
