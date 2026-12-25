---
name: spring-batch-job-design
description: "Use when: Spring Batch large file processing reliability."
license: MIT
---

# Spring Batch Job Design

Category: backend

## When to use

Spring Batch large file processing reliability. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Input files
- Chunk size
- Restart needs

## Steps

1. Chunk-oriented steps commit interval tuned to throughput.
2. Job repository persistence for restart from failure point.
3. Skip policy for bad records with listener logging.
4. Partitioning step for parallel file segments.
5. Idempotent writer upserts for rerun safety.
6. Monitor job executions metrics and alerts.

## Outputs

- Restartable batch job with skip handling.

## Limits and pitfalls

- Batch job in web app container competes for resources.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
