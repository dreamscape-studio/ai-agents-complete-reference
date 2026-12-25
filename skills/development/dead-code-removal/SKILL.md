---
name: dead-code-removal
description: "Use when: Unused code hides real execution paths and slows review."
license: MIT
---

# Dead Code Removal

## When to use

Unused code hides real execution paths and slows review.

## Inputs

Repo; coverage data; flag state; entry points.

## Steps

1. List candidates from unused-export/unreachable tooling
2. Rule out reflection, plugins, routes, dynamic dispatch
3. Check history and flags that may re-enable it
4. Remove in module batches, tests between batches
5. Delete orphaned tests, fixtures, docs

## Output

Smaller codebase plus removal log with reasons.

## Quality checks

- No dynamic reference found
- tests pass per batch
- size delta recorded

## Limits

Absence of coverage is not proof of deadness; keep flagged rollouts.
