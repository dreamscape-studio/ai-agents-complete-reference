---
name: regression-test-from-bug
description: "Use when: A fixed bug must never silently return."
license: MIT
---

# Regression Test From Bug

## When to use

A fixed bug must never silently return.

## Inputs

Bug report; reproduction; fix diff.

## Steps

1. Reproduce on pre-fix code with smallest input
2. Test at lowest level capturing failure
3. Verify fails-before, passes-after
4. Name test after scenario
5. Check neighboring cases from same root cause

## Output

Pinned regression proven against pre-fix code.

## Quality checks

- Fails/passes demonstrated
- neighbors considered
- name explains scenario

## Limits

Pin user-visible behavior, not fix internals.
