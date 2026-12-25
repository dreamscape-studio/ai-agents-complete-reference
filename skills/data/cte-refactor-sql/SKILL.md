---
name: cte-refactor-sql
description: "Use when: Nested subqueries are unreadable and possibly recomputed."
license: MIT
---

# CTE Refactor SQL

## When to use

Nested subqueries are unreadable and possibly recomputed.

## Inputs

Query; DB engine CTE behavior; performance profile.

## Steps

1. Name each CTE by its logical step
2. Check engine materialization behavior for repeated CTEs
3. Push predicates into earliest CTE possible
4. Remove CTEs that only rename columns
5. Verify identical results via row-count/checksum compare

## Output

Readable CTE query with result equivalence proof.

## Quality checks

- Equivalence checked
- materialization understood
- predicates pushed

## Limits

CTEs are not always optimization fences; behavior varies by engine.
