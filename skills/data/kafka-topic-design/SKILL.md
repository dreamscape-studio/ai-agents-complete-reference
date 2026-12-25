---
name: kafka-topic-design
description: "Use when: Event topics need partitioning, retention, and schema discipline."
license: MIT
---

# Kafka Topic Design

## When to use

Event topics need partitioning, retention, and schema discipline.

## Inputs

Event types; throughput; consumer groups; ordering needs.

## Steps

1. One topic per event type; name by domain fact
2. Partition key by ordering entity; check skew
3. Set retention by replay needs and storage math
4. Schema registry with compatibility rules enforced
5. Monitor consumer lag and under-replicated partitions

## Output

Topic design with schema compatibility and lag monitoring.

## Quality checks

- Key skew checked
- compatibility enforced
- retention math done

## Limits

Partition count chosen randomly limits consumer parallelism forever.
