---
name: ci-pipeline-design
description: "Use when: CI is slow, flaky, or missing the checks that catch real breaks."
license: MIT
---

# CI Pipeline Design

## When to use

CI is slow, flaky, or missing the checks that catch real breaks.

## Inputs

Repo; test suites; deployment targets.

## Steps

1. Order stages fast-fail: lint, unit, integration, build, e2e
2. Cache dependencies keyed by lockfile hash
3. Parallelize independent jobs; shard long suites
4. Make required checks explicit for merge protection
5. Publish artifacts and test reports per run

## Output

Pipeline design with stage budgets.

## Quality checks

- Fast feedback under agreed minutes
- required checks enforced
- cache hit rate known

## Limits

CI that everyone bypasses protects nothing.
