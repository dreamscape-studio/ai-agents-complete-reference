---
name: api-client-sdk-design
description: "Use when: Public API needs client SDK developers enjoy and trust."
license: MIT
---

# API Client Sdk Design

## When to use

Public API needs client SDK developers enjoy and trust.

## Inputs

API spec; target languages; auth flow.

## Steps

1. Generate base from spec; hand-write ergonomic layer above
2. Map errors to typed exceptions with codes preserved
3. Built-in retries with backoff only for idempotent calls
4. Pagination iterators hiding cursor mechanics
5. Version SDK with API; changelog per release

## Output

SDK design with typed errors and safe retries.

## Quality checks

- Generated+handwritten layers separated
- retries idempotent-only
- versioned

## Limits

Hand-writing entire SDK guarantees drift from API.
