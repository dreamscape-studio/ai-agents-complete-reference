---
name: graphql-schema-design
description: "Use when: GraphQL schema risks N+1 queries, over-fetching, or breaking changes."
license: MIT
---

# Graphql Schema Design

## When to use

GraphQL schema risks N+1 queries, over-fetching, or breaking changes.

## Inputs

Domain model; client query patterns; data sources.

## Steps

1. Model types around client needs, not tables
2. Plan resolver batching (dataloader) from day one
3. Design pagination as connections where lists grow
4. Deprecate fields with reason and sunset, never remove abruptly
5. Set query depth/complexity limits

## Output

Schema with batching, pagination, deprecation policy.

## Quality checks

- N+1 prevented by design
- limits set
- deprecation path documented

## Limits

Exposing the database schema directly leaks internals.
