---
name: clickhouse-analytics-queries
description: "Use when: ClickHouse OLAP queries over event data."
license: MIT
---

# Clickhouse Analytics Queries

Category: databases

## When to use

ClickHouse OLAP queries over event data. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Event volume
- Query patterns
- Retention

## Steps

1. MergeTree engine ordered by query filter columns.
2. Partition by month; avoid over-partitioning.
3. Materialised views for common aggregations incremental.
4. Use LowCardinality for enum-like string columns.
5. TTL expressions move cold data to cheaper storage.
6. Query with sampling for exploratory dashboards.

## Outputs

- Fast ClickHouse analytics over billions rows.

## Limits and pitfalls

- ClickHouse updates/deletes expensive; design append-only.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
