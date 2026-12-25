---
name: snowflake-warehouse-cost-performance
description: "Use when: Snowflake queries expensive and slow."
license: MIT
---

# Snowflake Warehouse Cost Performance

Category: databases

## When to use

Snowflake queries expensive and slow. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Warehouse sizes
- Tables
- Query history

## Steps

1. Cluster keys on large tables filtered columns.
2. Warehouse auto-suspend and multi-cluster for concurrency.
3. Result cache and persisted query results reuse.
4. Materialised views or dynamic tables for repeated aggregations.
5. Query profile operator breakdown for spilling joins.
6. Resource monitors alerts on credit consumption.

## Outputs

- Snowflake cost/performance tuned with monitors.

## Limits and pitfalls

- Credit consumption surprises without resource monitors.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
