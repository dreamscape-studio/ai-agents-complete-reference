---
name: idempotency-design
description: "Use when: Retried requests must not double-charge, double-create, or double-send."
license: MIT
---

# Idempotency Design

## When to use

Retried requests must not double-charge, double-create, or double-send.

## Inputs

Unsafe endpoints; client retry behavior; storage options.

## Steps

1. Identify operations needing idempotency keys
2. Store key with request hash and resulting response
3. Define key expiry and conflict behavior for payload mismatch
4. Handle concurrent duplicates with locking or unique constraint
5. Test double-submit and timeout-retry scenarios

## Output

Idempotent unsafe operations with tested retries.

## Quality checks

- Concurrent duplicate safe
- mismatch detected
- expiry defined

## Limits

Idempotency keys without payload hashing mask client bugs.
