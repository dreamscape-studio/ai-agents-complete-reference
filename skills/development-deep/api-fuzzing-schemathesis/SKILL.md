---
name: api-fuzzing-schemathesis
description: "Use when: API crashes on malformed inputs fuzzing would find."
license: MIT
---

# API Fuzzing Schemathesis

Category: testing

## When to use

API crashes on malformed inputs fuzzing would find. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Openapi schema
- Auth
- Test environment

## Steps

1. Generate property-based tests from OpenAPI with Schemathesis.
2. Check status codes never 500 on invalid input.
3. Validate responses against schema automatically.
4. Run stateful testing chaining operations via links.
5. Seed corpus with production-like payload shapes.
6. Triage failures into validation bugs vs schema errors.

## Outputs

- Fuzzed API with no 500s on malformed input.

## Limits and pitfalls

- Fuzzing shared environments can create junk data; isolate.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
