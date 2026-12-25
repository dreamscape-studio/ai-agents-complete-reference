---
name: openapi-spec-writing
description: "Use when: API needs a machine-readable contract clients can generate from."
license: MIT
---

# Openapi Spec Writing

## When to use

API needs a machine-readable contract clients can generate from.

## Inputs

Endpoints; schemas; auth scheme; examples.

## Steps

1. Describe operations with summaries, parameters, responses
2. Model schemas once; reference everywhere
3. Include realistic examples incl. error responses
4. Document auth and rate-limit headers
5. Validate spec in CI; generate client to smoke-test

## Output

Validated OpenAPI spec with examples.

## Quality checks

- Spec lints clean
- generated client works
- errors documented

## Limits

A spec drifting from implementation is worse than none.
