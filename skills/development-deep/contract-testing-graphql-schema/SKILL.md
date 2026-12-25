---
name: contract-testing-graphql-schema
description: "Use when: GraphQL schema changes break clients silently."
license: MIT
---

# Contract Testing GraphQL Schema

Category: testing

## When to use

GraphQL schema changes break clients silently. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Schema
- Client operations persisted

## Steps

1. Schema registry checks breaking changes in CI graphql-inspector.
2. Persisted queries allowlist in production.
3. Deprecate fields with reason and usage analytics before removal.
4. Client operation validation against new schema pre-deploy.
5. Federation composition checks where subgraphs exist.
6. Versionless evolution discipline documented.

## Outputs

- GraphQL schema evolution without client breakage.

## Limits and pitfalls

- Removing fields without usage data breaks unknown clients.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
