---
name: cloud-cost-finops-optimization
description: "Use when: Cloud bill growing faster than usage."
license: MIT
---

# Cloud Cost Finops Optimization

Category: cloud

## When to use

Cloud bill growing faster than usage. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Billing export
- Services
- Environments

## Steps

1. Tag resources by team/project; untagged report weekly.
2. Rightsize instances from utilisation metrics, not peaks alone.
3. Commitment discounts only for steady baseline load.
4. Schedule non-prod shutdown nights and weekends.
5. Storage lifecycle policies to infrequent access tiers.
6. Unit economics cost per request/customer tracked.

## Outputs

- Cost reduction plan with owner per item.

## Limits and pitfalls

- Optimising list price ignores engineering time tradeoffs.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
