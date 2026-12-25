---
name: postgres-partitioning-large-tables
description: "Use when: Postgres huge table partitioning strategy."
license: MIT
---

# Postgres Partitioning Large Tables

Category: databases

## When to use

Postgres huge table partitioning strategy. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Table size
- Query filters
- Retention

## Steps

1. Range partition by date aligning retention drops.
2. Partition pruning verified in EXPLAIN plans.
3. Unique indexes must include partition key constraint.
4. Automate partition creation ahead with pg_partman.
5. Attach/detach partitions for archival to cheaper storage.
6. Default partition monitoring for stray rows.

## Outputs

- Partitioned table with automated maintenance.

## Limits and pitfalls

- Partitioning small tables adds planner overhead.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
