---
name: api-documentation-openapi-generation
description: "Use when: API docs drift from implementation."
license: MIT
---

# API Documentation Openapi Generation

Category: devtools

## When to use

API docs drift from implementation. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Framework
- Endpoints
- Consumers

## Steps

1. Generate OpenAPI from code annotations or schemas.
2. Examples per endpoint tested against real responses.
3. Document error codes catalogue with meanings.
4. Publish docs portal versioned per API version.
5. Lint spec with Spectral rules in CI.
6. Generate client SDKs from spec for consumers.

## Outputs

- Accurate generated API documentation.

## Limits and pitfalls

- Generated docs still need human-written guides and concepts.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
