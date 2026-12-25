---
name: event-driven-design
description: "Use when: Services need async communication without coupling or lost events."
license: MIT
---

# Event Driven Design

## When to use

Services need async communication without coupling or lost events.

## Inputs

Event catalog; consistency needs; broker options.

## Steps

1. Define events as facts in past tense with versioned schemas
2. Use outbox pattern so DB write and event publish are atomic
3. Design consumers idempotent; ordering per aggregate key
4. Plan schema evolution and replay from retention
5. Monitor consumer lag and dead-letter topics

## Output

Event architecture with outbox and idempotent consumers.

## Quality checks

- Atomic publish via outbox
- lag monitored
- replay tested

## Limits

Dual writes to DB and broker without outbox lose events.
