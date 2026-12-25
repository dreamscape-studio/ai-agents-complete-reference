---
name: service-mesh-istio-traffic
description: "Use when: Istio service mesh traffic management and mTLS."
license: MIT
---

# Service Mesh Istio Traffic

Category: cloud

## When to use

Istio service mesh traffic management and mTLS. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Kubernetes services
- Traffic policies
- Observability

## Steps

1. Enable strict mTLS PeerAuthentication per namespace.
2. VirtualService canary weights with header-based routing for testers.
3. Circuit breaking outlier detection on destination rules.
4. Retry budgets to avoid retry storms amplifying outages.
5. Kiali topology and Jaeger tracing for mesh visibility.
6. Measure sidecar proxy resource overhead per pod.

## Outputs

- Mesh policies for canary, mTLS, resilience.

## Limits and pitfalls

- Mesh complexity cost; small clusters may not need it.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
