---
name: kubernetes-resource-requests-limits
description: "Use when: Kubernetes pods OOMKilled or throttled unpredictably."
license: MIT
---

# Kubernetes Resource Requests Limits

Category: cloud

## When to use

Kubernetes pods OOMKilled or throttled unpredictably. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Workloads
- Metrics
- Node sizes

## Steps

1. Set requests from measured usage percentiles via VPA recommendations.
2. Memory limits above working set; OOMKill is abrupt.
3. CPU limits cause throttling; consider requests-only for latency services.
4. Set LimitRanges and ResourceQuotas per namespace.
5. Use PodDisruptionBudgets for voluntary disruption safety.
6. Load test HPA scaling on custom metrics where CPU misleads.

## Outputs

- Right-sized pods with HPA and PDB coverage.

## Limits and pitfalls

- Requests too low cause noisy-neighbour evictions under pressure.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
