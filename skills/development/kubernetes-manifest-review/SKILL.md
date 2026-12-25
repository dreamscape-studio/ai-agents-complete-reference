---
name: kubernetes-manifest-review
description: "Use when: Manifests deploy but lack limits, probes, or safe rollout settings."
license: MIT
---

# Kubernetes Manifest Review

## When to use

Manifests deploy but lack limits, probes, or safe rollout settings.

## Inputs

Manifests; workload profile; cluster policies.

## Steps

1. Check resource requests/limits against real usage
2. Verify liveness/readiness probes hit meaningful endpoints
3. Review rollout strategy and disruption budgets
4. Audit RBAC and network policies per workload
5. Validate manifests with schema/policy tooling in CI

## Output

Manifest review with resource/probe/policy fixes.

## Quality checks

- Limits match usage
- probes meaningful
- policies enforced

## Limits

No resource limits means one pod can starve the node.
