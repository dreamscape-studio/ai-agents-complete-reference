---
name: warehouse-star-schema
description: "Use when: Analytical warehouse needs dimensional model for fast, clear queries."
license: MIT
---

# Warehouse Star Schema

## When to use

Analytical warehouse needs dimensional model for fast, clear queries.

## Inputs

Business processes; measures; dimensions; grain.

## Steps

1. Declare fact grain per process before building
2. Design conformed dimensions shared across facts
3. Handle slowly changing dimensions type per attribute
4. Define measures additive/semi/non-additive
5. Validate totals against source systems

## Output

Star schema with grain and SCD decisions.

## Quality checks

- Grain declared
- conformed dims
- totals validated

## Limits

Fact table without declared grain mixes grains and double-counts.
