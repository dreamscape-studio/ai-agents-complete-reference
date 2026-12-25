---
name: database-audit
description: "Use when: Auditing schema anti-patterns, query/index fit, integrity, concurrency, migrations, and tenancy."
license: MIT
---

# Database Audit

- Source: khasky/agent-skills (`database-audit`)
- Author: khasky
- Licence: MIT
- Source URL: https://github.com/khasky/agent-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Auditing schema anti-patterns, query/index fit, integrity, concurrency, migrations, and tenancy.

## Inputs

Schema, representative queries, volume, tenancy and compliance constraints.

## Steps

1. Inventory tables, keys, constraints, indexes, and migration history.
2. Check integrity: missing foreign keys, nullable keys, duplicate-prone uniques, orphan risk.
3. Match indexes to real query patterns; find unused, redundant, and missing indexes from plans.
4. Review concurrency: transaction scope, locking, isolation, and retry safety.
5. Review tenancy isolation and row-level security where applicable.
6. Rank findings by data-loss, correctness, and performance risk with concrete fixes.

## Outputs

Ranked audit findings with evidence, risk, and remediation steps; verdict where it gates a release.

## Limits and pitfalls

Read-only audit: do not apply schema changes. Without production statistics, mark performance findings as provisional.
