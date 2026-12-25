---
name: transaction-boundary-design
description: "Use when: Multi-step writes risk partial completion and inconsistency."
license: MIT
---

# Transaction Boundary Design

## When to use

Multi-step writes risk partial completion and inconsistency.

## Inputs

Write operations; consistency requirements; external calls.

## Steps

1. Identify atomic units: what must succeed or fail together
2. Keep transactions short; no network calls inside
3. Choose isolation level per anomaly risk
4. Handle deadlock/serialization retries at boundary
5. Use outbox/saga when spanning services

## Output

Transaction design with isolation and retry rules.

## Quality checks

- No external calls inside tx
- retry logic present
- anomalies considered

## Limits

Long transactions holding locks kill throughput.
