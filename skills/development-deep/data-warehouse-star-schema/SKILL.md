---
name: data-warehouse-star-schema
description: "Use when: Warehouse queries slow and metrics inconsistent."
license: MIT
---

# Data Warehouse Star Schema

Category: databases

## When to use

Warehouse queries slow and metrics inconsistent. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Business processes
- Dimensions
- Grain definition

## Steps

1. Declare grain per fact table before modelling.
2. Conform dimensions across facts for cross-process queries.
3. Type 2 slowly changing dimensions with effective dates.
4. Add aggregate tables for dashboard hot paths.
5. Define metrics once in semantic layer, not per dashboard.
6. Test reconciliation totals against source systems.

## Outputs

- Star schema with conformed dimensions and metrics.

## Limits and pitfalls

- Over-normalised warehouse schemas recreate OLTP query pain.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
