---
name: bigquery-slot-optimization
description: "Use when: BigQuery costs and slot contention management."
license: MIT
---

# BigQuery Slot Optimization

Category: databases

## When to use

BigQuery costs and slot contention management. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Datasets
- Query patterns
- Pricing model

## Steps

1. Partition and cluster tables by filter columns.
2. Avoid SELECT star; column pruning reduces bytes scanned.
3. Materialised views for dashboard aggregations.
4. Reservations flex slots for predictable workloads.
5. Query INFORMATION_SCHEMA jobs for expensive queries audit.
6. BI Engine acceleration for dashboard concurrency.

## Outputs

- BigQuery optimised bytes scanned and slots.

## Limits and pitfalls

- On-demand pricing punishes unpartitioned scans.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
