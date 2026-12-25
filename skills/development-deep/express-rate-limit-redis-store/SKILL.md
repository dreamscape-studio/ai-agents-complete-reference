---
name: express-rate-limit-redis-store
description: "Use when: Express API protection beyond basic rate limiting."
license: MIT
---

# Express Rate Limit Redis Store

Category: backend

## When to use

Express API protection beyond basic rate limiting. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Traffic
- Abuse patterns
- Redis

## Steps

1. Redis store limiter shared across instances.
2. Tiered limits by auth status and endpoint cost.
3. Slow-down delay middleware for credential endpoints.
4. IP allowlist for internal routes separate router.
5. Helmet headers and body size limits configured.
6. Log limiter hits for abuse pattern analysis.

## Outputs

- Abuse-resistant Express API layer.

## Limits and pitfalls

- Rate limiting by IP penalises shared NAT users.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
