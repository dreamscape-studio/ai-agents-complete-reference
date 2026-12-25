---
name: idempotency-key-api-design
description: "Use when: Payment-like API operations safe against retries."
license: MIT
---

# Idempotency Key API Design

Category: systems

## When to use

Payment-like API operations safe against retries. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Endpoints
- Client retry behaviour
- Storage

## Steps

1. Idempotency-Key header required on POST creates.
2. Store request fingerprint and response per key with TTL.
3. Conflict response when same key different payload.
4. Atomic claim of key before processing to handle concurrency.
5. Scope keys per account and endpoint.
6. Document retry guidance for client developers.

## Outputs

- Idempotent API operations retry-safe.

## Limits and pitfalls

- Keys without expiry storage grows unbounded.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
