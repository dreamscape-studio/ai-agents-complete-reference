---
name: connection-pool-tuning
description: "Use when: Database connections exhaust or sit idle under load."
license: MIT
---

# Connection Pool Tuning

## When to use

Database connections exhaust or sit idle under load.

## Inputs

Pool config; DB limits; query latency profile.

## Steps

1. Size pool from DB capacity and instance count math
2. Measure wait time for connection checkout
3. Set timeouts: checkout, idle, max lifetime
4. Align pool size with actual concurrency, not thread count alone
5. Load-test pool settings before production change

## Output

Pool sizing with checkout-wait evidence.

## Quality checks

- Math documented
- wait time measured
- timeouts set

## Limits

Bigger pool past DB capacity makes everything slower.
