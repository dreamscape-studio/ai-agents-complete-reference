---
name: webhook-design
description: "Use when: External systems need reliable event notification from your platform."
license: MIT
---

# Webhook Design

## When to use

External systems need reliable event notification from your platform.

## Inputs

Event catalog; consumer needs; delivery infrastructure.

## Steps

1. Define event payloads versioned and self-contained enough
2. Sign payloads; document verification
3. Retry with backoff and dead-letter after exhausting
4. Make consumers idempotent via event IDs; say so in docs
5. Provide replay tooling for missed deliveries

## Output

Webhook system spec: signing, retries, replay.

## Quality checks

- Signature verification documented
- retries bounded
- replay possible

## Limits

At-least-once delivery is reality; exactly-once promises break.
