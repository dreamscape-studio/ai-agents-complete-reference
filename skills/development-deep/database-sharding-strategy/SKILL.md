---
name: database-sharding-strategy
description: "Use when: Single database node outgrown; sharding considered."
license: MIT
---

# Database Sharding Strategy

Category: databases

## When to use

Single database node outgrown; sharding considered. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Data volume
- Tenant model
- Query patterns

## Steps

1. Shard by tenant or user ID aligning queries to one shard.
2. Plan cross-shard queries: scatter-gather or global tables.
3. Choose shard key avoiding hotspots from sequential IDs.
4. Build routing layer with shard map versioning.
5. Rebalance plan with dual-write migration per shard.
6. Exhaust vertical scaling, read replicas and archiving first.

## Outputs

- Sharding design with routing and rebalance plan.

## Limits and pitfalls

- Sharding is near-irreversible; premature sharding multiplies complexity.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
