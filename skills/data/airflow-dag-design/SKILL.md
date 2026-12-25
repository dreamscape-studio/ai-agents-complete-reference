---
name: airflow-dag-design
description: "Use when: Scheduled pipelines need reliable DAG structure and retries."
license: MIT
---

# Airflow Dag Design

## When to use

Scheduled pipelines need reliable DAG structure and retries.

## Inputs

Tasks; dependencies; schedules; failure modes.

## Steps

1. Make tasks idempotent and atomic per partition
2. Parameterize by logical date; support backfill
3. Set retries with backoff only for transient failures
4. Alert on SLA miss, not only task failure
5. Keep DAG files import-light; no heavy top-level code

## Output

DAG design supporting backfill with SLA alerts.

## Quality checks

- Backfill tested
- idempotent tasks
- SLA alerting on

## Limits

Using execution date wrongly breaks backfills silently.
