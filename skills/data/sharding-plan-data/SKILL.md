---
name: sharding-plan-data
description: "Use when: Single-node database outgrown; sharding is on the table."
license: MIT
---

# Sharding Plan Data

## When to use

Single-node database outgrown; sharding is on the table.

## Inputs

Data size; query patterns; tenant structure; growth forecast.

## Steps

1. Exhaust vertical/index/archive options first, with numbers
2. Choose shard key by query locality and even distribution
3. Plan cross-shard queries: scatter-gather cost or denormalize
4. Design rebalancing and shard-split procedure
5. Prototype with production-like skew

## Output

Sharding decision with key analysis and prototype.

## Quality checks

- Alternatives priced
- skew tested
- cross-shard cost stated

## Limits

Sharding before exhausting simpler options buys permanent complexity.
