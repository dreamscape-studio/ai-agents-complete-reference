---
name: completeness-monitoring
description: "Use when: Data completeness drops silently when sources break."
license: MIT
---

# Completeness Monitoring

## When to use

Data completeness drops silently when sources break.

## Inputs

Expected volumes; source schedules; historical baselines.

## Steps

1. Baseline expected rows/partitions per source and period
2. Alert on missing partitions and volume anomalies
3. Distinguish source outage from genuine zero activity
4. Dashboard freshness and completeness per critical table
5. Backfill procedure linked from alert

## Output

Completeness monitors with backfill runbook.

## Quality checks

- Baselines from history
- zero-vs-outage distinguished
- alerts actionable

## Limits

Row-count checks without seasonality false-alarm every weekend.
