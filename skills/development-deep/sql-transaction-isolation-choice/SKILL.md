---
name: sql-transaction-isolation-choice
description: "Use when: Concurrent transactions deadlock or read stale data."
license: MIT
---

# SQL Transaction Isolation Choice

Category: languages

## When to use

Concurrent transactions deadlock or read stale data. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Isolation level
- Contention points
- Consistency needs

## Steps

1. Default READ COMMITTED; raise only for proven anomalies.
2. Use SELECT FOR UPDATE SKIP LOCKED for job queues.
3. Keep transactions short; never hold across user think time.
4. Order row locks consistently to prevent deadlocks.
5. Retry serialisation failures with bounded backoff in app code.
6. Test concurrency with parallel sessions, not sequential unit tests.

## Outputs

- Isolation level chosen per anomaly risk.

## Limits and pitfalls

- Higher isolation trades throughput for consistency; measure both.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
