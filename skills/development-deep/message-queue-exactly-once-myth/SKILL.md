---
name: message-queue-exactly-once-myth
description: "Use when: Exactly-once processing claims evaluation for pipeline."
license: MIT
---

# Message Queue Exactly Once Myth

Category: systems

## When to use

Exactly-once processing claims evaluation for pipeline. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Broker
- Consumers
- Side effects
- Transactions

## Steps

1. Define semantics needed at-least-once plus idempotent sink.
2. Transactional outbox/inbox patterns combined.
3. Kafka transactions only within Kafka ecosystem boundaries.
4. Dedupe store retention matched to replay window.
5. Test duplicate delivery and crash between process and commit.
6. Document semantics honestly in architecture record.

## Outputs

- Effectively-once pipeline via idempotency.

## Limits and pitfalls

- Exactly-once across external systems impossible generally.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
