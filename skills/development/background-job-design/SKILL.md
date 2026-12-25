---
name: background-job-design
description: "Use when: Slow work must leave the request path reliably."
license: MIT
---

# Background Job Design

## When to use

Slow work must leave the request path reliably.

## Inputs

Job types; queue system; failure tolerance.

## Steps

1. Define job payload minimal: IDs, not serialized objects
2. Make handlers idempotent; retries will happen
3. Set retry policy with backoff and dead-letter queue
4. Add job visibility: status, progress, failure reason
5. Plan poison-job handling and manual replay

## Output

Job system design with retry/DLQ/replay.

## Quality checks

- Idempotent handlers
- DLQ monitored
- replay tooling exists

## Limits

Exactly-once job execution is a myth; design for at-least-once.
