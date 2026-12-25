---
name: kafka-consumer-lag-management
description: "Use when: Kafka consumers fall behind and lag grows."
license: MIT
---

# Kafka Consumer Lag Management

Category: databases

## When to use

Kafka consumers fall behind and lag grows. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Topic partitions
- Consumer group
- Processing time

## Steps

1. Monitor lag per partition with kafka-exporter or Burrow.
2. Add partitions and consumers together; consumers beyond partitions idle.
3. Batch processing and commit offsets after successful handling.
4. Use max.poll.records tuning for slow record processing.
5. Handle poison messages to dead-letter topic after retries.
6. Rebalance storms: set session timeout and cooperative sticky assignor.

## Outputs

- Consumer lag bounded with DLQ handling.

## Limits and pitfalls

- Ordering guarantees only within partition; design keys accordingly.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
