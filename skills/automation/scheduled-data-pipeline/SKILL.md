---
name: scheduled-data-pipeline
description: "Use when designing extract, transform, load pipelines between systems."
license: MIT
---

# Scheduled Data Pipeline

## When to use

Data must move and reshape reliably on a schedule.

## Inputs

- Source and target systems
- Transformation rules
- Volumes and frequency
- Failure recovery needs

## Steps

1. Profile sources: volume, change rate, quality issues
2. Design staging, transformation, and load stages separately
3. Make loads idempotent and restartable from checkpoints
4. Reconcile row counts and key totals after each run
5. Monitor freshness and alert on stale data

## Output

An ETL design with reconciliation and freshness monitoring.

## Quality checks

- Runs restart without duplication
- Counts reconcile every run
- Stale data alerts promptly

## Limits

- Pipelines moving personal data need lawful basis and security review
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
