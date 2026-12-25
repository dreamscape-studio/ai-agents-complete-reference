---
name: django-celery-task-design
description: "Use when: Celery tasks duplicate, lose or block work."
license: MIT
---

# Django Celery Task Design

Category: backend

## When to use

Celery tasks duplicate, lose or block work. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Broker
- Task types
- Idempotency needs

## Steps

1. Make tasks idempotent with natural keys or dedupe table.
2. Set acks_late and visibility timeout matched to task duration.
3. Route queues by priority and resource profile.
4. Use exponential backoff retries with jitter, capped attempts.
5. Pass IDs not ORM objects as task arguments.
6. Monitor with Flower and alert on queue age, not just length.

## Outputs

- Reliable Celery tasks safe to retry.

## Limits and pitfalls

- Exactly-once delivery does not exist; design for at-least-once.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
