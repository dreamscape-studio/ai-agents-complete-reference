---
name: load-test-plan
description: "Use when: Traffic peaks must be proven survivable before launch."
license: MIT
---

# Load Test Plan

## When to use

Traffic peaks must be proven survivable before launch.

## Inputs

Forecasts; critical endpoints; SLOs; staging capacity.

## Steps

1. Model workload mix from real analytics
2. Ramp gradually to find latency knee
3. Measure percentiles/errors, not averages
4. Name first saturating resource
5. Define SLO-tied pass criteria before running

## Output

Load report with saturation point and bottleneck.

## Quality checks

- Production-like mix
- p95/p99 reported
- bottleneck evidenced

## Limits

Never load-test production/third parties without permission.
