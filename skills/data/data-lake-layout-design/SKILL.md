---
name: data-lake-layout-design
description: "Use when: Lake storage needs layout for query performance and governance."
license: MIT
---

# Data Lake Layout Design

## When to use

Lake storage needs layout for query performance and governance.

## Inputs

Data volumes; query engines; access patterns.

## Steps

1. Zone layout: raw, cleaned, curated with promotion rules
2. Partition by date/domain matching query filters
3. File format and size targets for scan efficiency
4. Catalog tables with schema and ownership metadata
5. Lifecycle policies per zone

## Output

Lake layout with zones, partitioning, catalog.

## Quality checks

- Zones governed
- file sizes sane
- catalog complete

## Limits

Data lake without catalog becomes data swamp.
