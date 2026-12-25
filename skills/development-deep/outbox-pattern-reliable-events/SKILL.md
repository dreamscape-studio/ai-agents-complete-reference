---
name: outbox-pattern-reliable-events
description: "Use when: DB writes and event publishing diverge on crashes."
license: MIT
---

# Outbox Pattern Reliable Events

Category: backend

## When to use

DB writes and event publishing diverge on crashes. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Database
- Broker
- Event consumers

## Steps

1. Write events to outbox table in same transaction as state.
2. Relay via polling publisher or Debezium CDC.
3. Mark published only after broker ack; consumers dedupe by event ID.
4. Order events per aggregate with sequence numbers.
5. Clean published outbox rows on retention schedule.
6. Test crash between commit and publish recovery.

## Outputs

- Atomic state-plus-event publishing.

## Limits and pitfalls

- Polling relay adds latency; CDC adds infrastructure.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
