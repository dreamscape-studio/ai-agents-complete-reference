---
name: timescaledb-time-series-design
description: "Use when: Postgres time-series data outgrows plain tables."
license: MIT
---

# Timescaledb Time Series Design

Category: databases

## When to use

Postgres time-series data outgrows plain tables. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Ingest rate
- Retention
- Query patterns

## Steps

1. Convert to hypertable partitioned by time interval sized to memory.
2. Compression policies for chunks older than hot window.
3. Continuous aggregates for dashboard rollups.
4. Retention policies dropping old chunks automatically.
5. Indexes on device id plus time descending.
6. Downsample before long-term archive to object storage.

## Outputs

- Timescale hypertable with compression and aggregates.

## Limits and pitfalls

- Chunk interval wrong size hurts both ingest and query.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
