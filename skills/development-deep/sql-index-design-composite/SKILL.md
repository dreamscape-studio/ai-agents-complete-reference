---
name: sql-index-design-composite
description: "Use when: Slow SQL queries despite single-column indexes existing."
license: MIT
---

# SQL Index Design Composite

Category: languages

## When to use

Slow SQL queries despite single-column indexes existing. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Query patterns
- Selectivity
- Write volume

## Steps

1. Order composite columns: equality first, then range, then sort.
2. Use covering indexes with INCLUDE for read-heavy queries.
3. Check execution plan for index seeks vs scans after adding.
4. Drop redundant indexes that are prefixes of others.
5. Measure write amplification on INSERT-heavy tables.
6. Rebuild or reorganise based on fragmentation metrics.

## Outputs

- Composite indexes matched to real query shapes.

## Limits and pitfalls

- Every index taxes writes; unused indexes are pure cost.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
