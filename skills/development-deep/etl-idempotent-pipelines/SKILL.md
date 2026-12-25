---
name: etl-idempotent-pipelines
description: "Use when: ETL reruns duplicate or corrupt warehouse data."
license: MIT
---

# ETL Idempotent Pipelines

Category: databases

## When to use

ETL reruns duplicate or corrupt warehouse data. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Sources
- Load patterns
- Partition strategy

## Steps

1. Load by partition with delete-then-insert or merge per batch.
2. Track batch IDs and source watermarks in control table.
3. Stage raw data immutable for replayability.
4. Validate row counts and checksums source vs target.
5. Handle late-arriving data with lookback windows.
6. Alert on freshness SLA breaches per dataset.

## Outputs

- Rerunnable ETL with reconciliation checks.

## Limits and pitfalls

- Non-idempotent pipelines make every failure a manual cleanup.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
