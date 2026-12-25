---
name: rest-api-hateoas-vs-pragmatic
description: "Use when: API design debate blocks shipping REST endpoints."
license: MIT
---

# Rest API Hateoas Vs Pragmatic

Category: backend

## When to use

API design debate blocks shipping REST endpoints. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Clients
- Discoverability needs
- Team conventions

## Steps

1. Use resource URLs and HTTP semantics correctly first.
2. Add links only where clients actually follow them.
3. Standardise error format and pagination across endpoints.
4. Version via URL or header consistently, documented.
5. Generate OpenAPI from code or code from spec, one source.
6. Contract test responses against schema in CI.

## Outputs

- Pragmatic REST API with consistent conventions.

## Limits and pitfalls

- Pure HATEOAS rarely pays off for first-party clients.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
