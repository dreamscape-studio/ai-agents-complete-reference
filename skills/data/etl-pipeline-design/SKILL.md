---
name: etl-pipeline-design
description: "Use when: Raw sources must become trusted modeled tables reliably."
license: MIT
---

# ETL Pipeline Design

## When to use

Raw sources must become trusted modeled tables reliably.

## Inputs

Sources; target model; SLAs; volume.

## Steps

1. Define extract method per source: full, incremental, CDC
2. Land raw immutable; transform in versioned steps
3. Build idempotent loads keyed by natural keys/partitions
4. Add quality gates between stages
5. Monitor row counts, freshness, failures with alerts

## Output

Pipeline design with idempotency and gates.

## Quality checks

- Raw landed immutable
- reruns safe
- gates block bad data

## Limits

Non-idempotent pipelines double-load on every retry.
