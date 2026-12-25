---
name: materialized-view-refresh
description: "Use when: Precomputed aggregates need refresh strategy balancing freshness/cost."
license: MIT
---

# Materialized View Refresh

## When to use

Precomputed aggregates need refresh strategy balancing freshness/cost.

## Inputs

Query cost; freshness needs; change volume.

## Steps

1. Measure full refresh cost and data change rate
2. Choose incremental vs full refresh by engine support
3. Schedule refresh off-peak; monitor duration growth
4. Handle concurrent refresh without locking readers
5. Alert on stale materialization beyond SLA

## Output

Refresh strategy with staleness monitoring.

## Quality checks

- Cost measured
- readers unblocked
- staleness alerted

## Limits

Materialized view nobody refreshes becomes wrong data with confidence.
