---
name: load-testing-k6-scenarios
description: "Use when: Load tests unrealistic; production surprises remain."
license: MIT
---

# Load Testing K6 Scenarios

Category: testing

## When to use

Load tests unrealistic; production surprises remain. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Traffic profile
- Slos
- Test environment

## Steps

1. Model scenarios: ramp, spike, soak with k6 executors.
2. Set thresholds on p95 latency and error rate failing CI.
3. Use realistic data cardinality; avoid cache-friendly repetition.
4. Correlate k6 results with server metrics dashboards.
5. Test from multiple regions if users are global.
6. Clean test data and rate-limit safeguards for shared envs.

## Outputs

- Load test report against SLO thresholds.

## Limits and pitfalls

- Load testing production needs explicit permission and safeguards.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
