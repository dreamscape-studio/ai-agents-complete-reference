---
name: graph-data-modeling
description: "Use when: Relationship-heavy data may fit graph model better than joins."
license: MIT
---

# Graph Data Modeling

## When to use

Relationship-heavy data may fit graph model better than joins.

## Inputs

Relationship types; traversal queries; data volume.

## Steps

1. Identify entities, relationships, and their properties
2. Model traversal queries: depth, direction, filters
3. Decide property placement: node vs edge
4. Plan supernode handling for high-degree entities
5. Compare against relational recursive queries honestly

## Output

Graph model with traversal prototypes.

## Quality checks

- Traversals prototyped
- supernodes handled
- relational alternative compared

## Limits

Graph database for simple lookups is over-engineering.
