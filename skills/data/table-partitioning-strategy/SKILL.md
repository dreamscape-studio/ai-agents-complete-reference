---
name: table-partitioning-strategy
description: "Use when: Huge table needs partitioning for pruning and maintenance."
license: MIT
---

# Table Partitioning Strategy

## When to use

Huge table needs partitioning for pruning and maintenance.

## Inputs

Table size/growth; query filters; retention needs.

## Steps

1. Choose partition key matching dominant filter (usually time)
2. Size partitions for maintenance operations, not too many
3. Verify partition pruning in plans for top queries
4. Plan partition lifecycle: create ahead, archive/drop old
5. Check unique constraints implications of partition key

## Output

Partitioning design with pruning verification.

## Quality checks

- Pruning proven in plans
- lifecycle automated
- constraints considered

## Limits

Partitioning by wrong key adds overhead with no pruning.
