---
name: time-series-schema-design
description: "Use when: Metrics/events over time need schema for ingest and downsampling."
license: MIT
---

# Time Series Schema Design

## When to use

Metrics/events over time need schema for ingest and downsampling.

## Inputs

Event rate; retention; query patterns; cardinality.

## Steps

1. Choose timestamp precision and tag/dimension set
2. Control tag cardinality; IDs as fields not tags where apt
3. Define downsampling/rollup tiers by age
4. Partition/chunk by time for retention drops
5. Test query performance at full retention volume

## Output

Time-series schema with rollup tiers.

## Quality checks

- Cardinality bounded
- rollups defined
- full-volume queries tested

## Limits

High-cardinality tags explode series count and memory.
