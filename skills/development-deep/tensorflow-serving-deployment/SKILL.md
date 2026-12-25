---
name: tensorflow-serving-deployment
description: "Use when: TensorFlow model serving in production with versioning."
license: MIT
---

# TensorFlow Serving Deployment

Category: ml-data

## When to use

TensorFlow model serving in production with versioning. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Savedmodel
- Latency budget
- Traffic pattern

## Steps

1. Export SavedModel with serving signatures defined.
2. Serve via TF Serving or Triton with model version policies.
3. Batch requests dynamically for GPU throughput.
4. Warm up model versions before routing traffic.
5. Monitor prediction drift and input feature distributions.
6. Canary new model version with shadow traffic comparison.

## Outputs

- Versioned model serving with canary rollout.

## Limits and pitfalls

- Model files without preprocessing parity cause silent skew.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
