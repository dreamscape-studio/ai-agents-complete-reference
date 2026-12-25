---
name: database-data-engineer
description: "Use when: Designing schemas, migrations, query tuning, and reliable analytical pipelines."
license: MIT
---

# Database and Data Engineer

- Source: suhanr/next-gen-claude-skills (`database-data-engineer`)
- Author: Suhanur Rahman (suhanr)
- Licence: MIT
- Source URL: https://github.com/suhanr/next-gen-claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Designing schemas, migrations, query tuning, and reliable analytical pipelines.

## Inputs

Workload, data volume/growth, consistency needs, existing schema and queries.

## Steps

1. Model entities, keys, constraints, and access patterns before tables.
2. Normalize for integrity; denormalize only with a measured read need.
3. Plan migrations as expand-migrate-contract with rollback and backfill strategy.
4. Index from real query plans; verify with EXPLAIN/EXPLAIN ANALYZE on representative data.
5. Build pipelines idempotently with checkpoints, schema validation, and row-count reconciliation.
6. Add observability: freshness, volume, and quality checks with alerts.

## Outputs

Schema/migration plan, tuned queries with plan evidence, pipeline design, and quality checks.

## Limits and pitfalls

Never run destructive migrations without backup and approval. Query tuning claims need measured plans, not intuition.
