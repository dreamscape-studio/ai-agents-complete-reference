---
name: dynamodb-single-table-design
description: "Use when: DynamoDB design for known access patterns."
license: MIT
---

# Dynamodb Single Table Design

Category: databases

## When to use

DynamoDB design for known access patterns. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Access patterns list
- Entities
- Throughput

## Steps

1. List access patterns before keys; single table with PK/SK patterns.
2. GSIs designed per query pattern with sparse indexes where useful.
3. Item collections model one-to-many within partition.
4. On-demand vs provisioned capacity by traffic predictability.
5. TTL attribute for expiring items.
6. Test hot partition risk with key cardinality analysis.

## Outputs

- Single-table design serving listed patterns.

## Limits and pitfalls

- Access pattern changes later may require new GSIs or redesign.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
