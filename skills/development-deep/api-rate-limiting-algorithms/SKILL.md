---
name: api-rate-limiting-algorithms
description: "Use when: API rate limiting needs fairness across clients."
license: MIT
---

# API Rate Limiting Algorithms

Category: systems

## When to use

API rate limiting needs fairness across clients. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Client tiers
- Burst allowance
- Distributed deployment

## Steps

1. Choose token bucket for burst tolerance or sliding window for smoothness.
2. Store counters in Redis with Lua atomic scripts.
3. Return 429 with Retry-After and limit headers.
4. Key limits by API key plus IP for unauthenticated.
5. Separate limits per endpoint cost class.
6. Load test limiter accuracy under concurrency.

## Outputs

- Fair distributed rate limiting.

## Limits and pitfalls

- Clock skew across nodes skews window algorithms.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
