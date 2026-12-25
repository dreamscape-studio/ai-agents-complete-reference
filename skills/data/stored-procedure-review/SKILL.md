---
name: stored-procedure-review
description: "Use when: Stored procedures hide logic, errors, and performance traps."
license: MIT
---

# Stored Procedure Review

## When to use

Stored procedures hide logic, errors, and performance traps.

## Inputs

Procedure code; callers; execution stats.

## Steps

1. Inventory procedures: purpose, callers, last execution
2. Check error handling and transaction scope inside
3. Find cursor/row-by-row logic replaceable set-based
4. Review dynamic SQL for injection and plan cache pollution
5. Version procedures in source control like code

## Output

Procedure audit with set-based rewrite candidates.

## Quality checks

- Callers known
- dynamic SQL checked
- versioned in repo

## Limits

Logic only in database escapes code review and testing.
