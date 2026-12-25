---
name: pipeline-backfill-plan
description: "Use when: Historical data must be reprocessed after logic fix or new source."
license: MIT
---

# Pipeline Backfill Plan

## When to use

Historical data must be reprocessed after logic fix or new source.

## Inputs

Date range; pipeline; downstream consumers; compute budget.

## Steps

1. Estimate backfill cost/time per partition; sample first
2. Run backfill in controlled parallelism off-peak
3. Notify downstream of restated data and timing
4. Reconcile backfilled vs previous totals; explain deltas
5. Mark restated periods in metadata

## Output

Backfill execution with reconciliation and comms.

## Quality checks

- Sample timed
- deltas explained
- downstream notified

## Limits

Backfilling production during peak starves live pipelines.
