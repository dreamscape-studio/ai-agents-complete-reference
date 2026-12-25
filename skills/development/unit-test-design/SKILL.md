---
name: unit-test-design
description: "Use when: Logic needs fast focused tests pinning behavior, not implementation."
license: MIT
---

# Unit Test Design

## When to use

Logic needs fast focused tests pinning behavior, not implementation.

## Inputs

Unit under test; specification; existing test style.

## Steps

1. List behaviors: happy path, boundaries, errors, transitions
2. Double only slow/nondeterministic collaborators
3. Name tests by scenario and outcome
4. Assert observable results, not internal state
5. Verify each test fails on a planted bug

## Output

Behavior tests running in milliseconds.

## Quality checks

- All behaviors covered
- planted bugs caught
- order-independent

## Limits

Do not mock the unit itself or assert mock call counts over outcomes.
