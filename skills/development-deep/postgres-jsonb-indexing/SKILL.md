---
name: postgres-jsonb-indexing
description: "Use when: JSONB queries in Postgres are slow or unindexed."
license: MIT
---

# Postgres Jsonb Indexing

Category: databases

## When to use

JSONB queries in Postgres are slow or unindexed. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Query operators used
- Document shapes
- Volume

## Steps

1. Use GIN index for containment @> queries on whole document.
2. Expression indexes for hot extracted fields with casts.
3. Validate document shape with CHECK constraints or app schema.
4. Avoid JSONB for relational data needing joins and constraints.
5. Analyse with EXPLAIN ANALYZE for bitmap index scans.
6. Consider generated columns for frequently filtered fields.

## Outputs

- Indexed JSONB with shape discipline.

## Limits and pitfalls

- GIN indexes are large and slow writes on big documents.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
