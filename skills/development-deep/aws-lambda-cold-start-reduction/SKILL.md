---
name: aws-lambda-cold-start-reduction
description: "Use when: Lambda cold starts breach API latency budgets."
license: MIT
---

# AWS Lambda Cold Start Reduction

Category: cloud

## When to use

Lambda cold starts breach API latency budgets. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Runtime
- Package size
- Vpc config
- Traffic pattern

## Steps

1. Measure init duration separately in CloudWatch logs.
2. Trim deployment package; lazy-load heavy SDK modules.
3. Use SnapStart for Java or provisioned concurrency for critical paths.
4. Avoid VPC unless needed; Hyperplane ENIs improved but still cost.
5. Keep functions small; split rarely used code paths.
6. Choose arm64 architecture for price-performance.

## Outputs

- Cold start p99 within budget measured.

## Limits and pitfalls

- Provisioned concurrency costs money idle; target only hot functions.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
