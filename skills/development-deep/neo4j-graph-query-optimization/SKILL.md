---
name: neo4j-graph-query-optimization
description: "Use when: Neo4j Cypher queries slow on traversals."
license: MIT
---

# Neo4j Graph Query Optimization

Category: databases

## When to use

Neo4j Cypher queries slow on traversals. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Graph model
- Query patterns
- Indexes

## Steps

1. Profile queries with PROFILE and inspect db hits.
2. Create indexes on node properties used as entry points.
3. Avoid unbounded variable-length paths; cap depth.
4. Model relationship direction consistently for traversal.
5. Use parameters not string interpolation for plan caching.
6. Batch imports with LOAD CSV periodic commit or neo4j-admin import.

## Outputs

- Optimised Cypher with profile evidence.

## Limits and pitfalls

- Supernodes with millions of relationships need special handling.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
