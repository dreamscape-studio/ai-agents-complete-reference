---
name: cassandra-data-modeling
description: "Use when: Cassandra queries fail or hot-partition under load."
license: MIT
---

# Cassandra Data Modeling

Category: databases

## When to use

Cassandra queries fail or hot-partition under load. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Query list
- Partition keys
- Consistency needs

## Steps

1. Model tables per query, denormalise deliberately.
2. Choose partition keys with high cardinality and even distribution.
3. Cluster columns match ORDER BY needs in queries.
4. Set consistency level per operation: QUORUM default, ONE for metrics.
5. Avoid secondary indexes on high-cardinality columns.
6. Test with realistic data volumes for partition size.

## Outputs

- Query-first Cassandra schema without hot partitions.

## Limits and pitfalls

- Relational normalisation in Cassandra guarantees pain.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
