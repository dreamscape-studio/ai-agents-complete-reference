---
name: redis-streams-event-processing
description: "Use when: Redis Streams consumer groups for event processing."
license: MIT
---

# Redis Streams Event Processing

Category: databases

## When to use

Redis Streams consumer groups for event processing. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Producers
- Consumers
- Acknowledgement needs

## Steps

1. Consumer groups with XREADGROUP and XACK after processing.
2. Pending entries list monitoring and XAUTOCLAIM for dead consumers.
3. Trim streams MAXLEN approximate to bound memory.
4. Idempotent consumers keyed by event ID.
5. Dead letter handling after max delivery attempts.
6. Throughput test vs Kafka for scale decision.

## Outputs

- Stream processing with pending recovery.

## Limits and pitfalls

- Redis persistence config decides event loss on crash.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
