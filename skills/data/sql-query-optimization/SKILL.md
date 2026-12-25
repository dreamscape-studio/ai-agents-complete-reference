---
name: sql-query-optimization
description: "Use when: Slow SQL needs optimization grounded in execution plans."
license: MIT
---

# SQL Query Optimization

## When to use

Slow SQL needs optimization grounded in execution plans.

## Inputs

Query; schema; indexes; row counts; explain output.

## Steps

1. Capture actual execution plan with row counts, not estimates only
2. Find seq scans, nested loops on big tables, sort/hash spills
3. Check predicate sargability: functions on columns, implicit casts
4. Rewrite or index; change one thing at a time
5. Re-measure with same parameters and cache state noted

## Output

Optimized query with before/after plans and timings.

## Quality checks

- Actual plans compared
- sargability fixed
- timings same conditions

## Limits

Optimizing against tiny dev data picks wrong plans.
