---
name: kubernetes-network-policies-zero-trust
description: "Use when: Kubernetes pod network segmentation zero trust."
license: MIT
---

# Kubernetes Network Policies Zero Trust

Category: cloud

## When to use

Kubernetes pod network segmentation zero trust. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Namespaces
- Services
- Traffic matrix

## Steps

1. Default deny ingress/egress per namespace baseline.
2. Allow rules by pod labels and ports explicit.
3. DNS egress allowance often forgotten breakage.
4. CNI supporting policies Calico/Cilium verification.
5. Test policies with connectivity checks in staging.
6. Egress to external APIs via FQDN policies where CNI supports.

## Outputs

- Segmented cluster network policies.

## Limits and pitfalls

- Network policies are L3/L4; identity needs service mesh.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
