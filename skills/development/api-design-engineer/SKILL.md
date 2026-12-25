---
name: api-design-engineer
description: "Use when: Designing or reviewing an HTTP API, OpenAPI contract, error format, pagination, idempotency, versioning, or REST/GraphQL/gRPC choice."
license: MIT
---

# API Design Engineer

- Source: suhanr/next-gen-claude-skills (`api-design-engineer`)
- Author: Suhanur Rahman (suhanr)
- Licence: MIT
- Source URL: https://github.com/suhanr/next-gen-claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Designing or reviewing an HTTP API, OpenAPI contract, error format, pagination, idempotency, versioning, or REST/GraphQL/gRPC choice.

## Inputs

Consumer jobs, existing endpoints/clients, auth model, data sensitivity, compatibility constraints.

## Steps

1. List consumer jobs before resources; do not mirror database tables.
2. Choose REST+JSON+OpenAPI by default; justify GraphQL, gRPC, webhooks, or polling from constraints.
3. Model nouns, stable opaque IDs, server-owned and immutable fields.
4. Specify every operation: method, path, request, success and error responses, auth scope, idempotency, and rate limit.
5. Use one error shape (prefer RFC 9457 problem+json), cursor pagination with capped limits, RFC 3339 UTC timestamps, and money as integer minor units plus currency.
6. Write and lint the OpenAPI document before implementation; generate mocks and review with a real consumer.
7. Classify changes as additive or breaking; plan Deprecation/Sunset headers, changelog, and migration guidance.

## Outputs

Resource model, validated OpenAPI document, example requests/responses, error catalog, auth matrix, and breaking-change checklist.

## Limits and pitfalls

Do not claim contract tests passed unless run. Per-object authorization must be checked; route-level auth alone permits BOLA/IDOR. Avoid unbounded lists and 200 responses carrying error bodies.
