---
name: vacuum-analyze-tuning
description: "Use when: Table bloat and stale stats degrade PostgreSQL-style workloads."
license: MIT
---

# Vacuum Analyze Tuning

## When to use

Table bloat and stale stats degrade PostgreSQL-style workloads.

## Inputs

Table churn; autovacuum settings; bloat estimates.

## Steps

1. Identify high-churn tables and bloat levels
2. Tune autovacuum thresholds per table size/churn
3. Ensure analyze keeps planner stats fresh after bulk loads
4. Schedule manual vacuum windows for worst tables
5. Monitor dead tuples and last-vacuum age

## Output

Vacuum tuning with bloat monitoring.

## Quality checks

- Churn tables tuned
- stats fresh
- dead tuples tracked

## Limits

Disabling autovacuum to save I/O guarantees eventual bloat crisis.
