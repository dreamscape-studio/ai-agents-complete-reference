---
name: serverless-event-architecture
description: "Use when: Event-driven serverless workflows hard to debug."
license: MIT
---

# Serverless Event Architecture

Category: cloud

## When to use

Event-driven serverless workflows hard to debug. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Event sources
- Functions
- Ordering needs

## Steps

1. Use EventBridge rules routing by event type and source.
2. Schema registry for event contracts with versioning.
3. Idempotent handlers keyed by event ID in DynamoDB.
4. Dead-letter queues with alarms and replay tooling.
5. Step Functions for multi-step orchestration visibility.
6. Trace events end-to-end with correlation IDs.

## Outputs

- Debuggable event architecture with DLQ replay.

## Limits and pitfalls

- Eventual consistency surprises users without UI feedback.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
