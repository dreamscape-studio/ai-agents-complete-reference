---
name: feature-store-ml-pipelines
description: "Use when: ML features differ between training and serving."
license: MIT
---

# Feature Store ML Pipelines

Category: databases

## When to use

ML features differ between training and serving. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Feature definitions
- Online store
- Latency needs

## Steps

1. Define features once; compute offline and online from same code.
2. Point-in-time correct joins to prevent label leakage.
3. Materialise online features to Redis or DynamoDB with TTLs.
4. Monitor feature drift and null rates in production.
5. Version feature views; models pin feature versions.
6. Backfill features with same transformations as streaming.

## Outputs

- Consistent training/serving features.

## Limits and pitfalls

- Feature stores add infra; small teams may start with shared library.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
