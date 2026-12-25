---
name: airflow-dag-idempotency-backfill
description: "Use when: Airflow DAGs brittle, backfills painful."
license: MIT
---

# Airflow Dag Idempotency Backfill

Category: databases

## When to use

Airflow DAGs brittle, backfills painful. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Pipelines
- Schedules
- Dependencies
- Slas

## Steps

1. Make tasks idempotent with partition-date templating.
2. Use TaskFlow API and dynamic task mapping for fan-out.
3. Set retries with exponential backoff per task criticality.
4. Avoid top-level code hitting APIs during DAG parsing.
5. Use datasets or sensors for cross-DAG dependencies.
6. Test DAGs with dag.test and unit tests for operators.

## Outputs

- Idempotent DAGs safe to backfill.

## Limits and pitfalls

- Airflow is orchestrator, not compute engine; push work out.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
