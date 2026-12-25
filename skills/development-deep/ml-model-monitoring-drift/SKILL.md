---
name: ml-model-monitoring-drift
description: "Use when: Deployed model degrades silently over time."
license: MIT
---

# ML Model Monitoring Drift

Category: ml-data

## When to use

Deployed model degrades silently over time. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Prediction logs
- Feature distributions
- Labels delay

## Steps

1. Monitor input drift PSI/KS per feature weekly.
2. Track prediction distribution and confidence shifts.
3. Join delayed labels to compute true performance decay.
4. Alert thresholds tuned to avoid alarm fatigue.
5. Retraining trigger policy based on drift plus performance.
6. Shadow evaluate candidate model before promotion.

## Outputs

- Drift monitoring with retraining triggers.

## Limits and pitfalls

- Drift alerts without label feedback cannot prove harm.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
