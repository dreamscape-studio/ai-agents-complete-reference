---
name: optimistic-ui-design
description: "Use when: Actions feel slow waiting for server confirmation."
license: MIT
---

# Optimistic UI Design

## When to use

Actions feel slow waiting for server confirmation.

## Inputs

Action types; failure rates; conflict potential.

## Steps

1. Apply optimistic update only where failure is rare/reversible
2. Roll back visibly with explanation on failure
3. Queue mutations in order for same entity
4. Reconcile with server response IDs/timestamps
5. Disable optimistic path for money/safety actions

## Output

Optimistic patterns with rollback behavior.

## Quality checks

- Rollback tested
- ordering preserved
- excluded actions listed

## Limits

Optimistic success UI for payments misleads users.
