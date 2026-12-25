---
name: graphql-schema-federation
description: "Use when: Multiple teams own parts of one GraphQL graph."
license: MIT
---

# GraphQL Schema Federation

Category: backend

## When to use

Multiple teams own parts of one GraphQL graph. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Services
- Entity keys
- Gateway choice

## Steps

1. Define entities with @key fields owned by one subgraph.
2. Use Apollo Federation or Hive gateway with composition checks in CI.
3. Version subgraphs independently; contract-test schema changes.
4. Avoid sharing types across subgraphs without ownership.
5. Monitor resolver latency per subgraph with tracing.
6. Plan entity reference resolvers for cross-service joins.

## Outputs

- Federated graph with CI composition gates.

## Limits and pitfalls

- Federation adds operational cost; monolith schema may suffice.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
