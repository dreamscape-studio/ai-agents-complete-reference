---
name: consent-tracking-data
description: "Use when: Consent state must gate data processing reliably."
license: MIT
---

# Consent Tracking Data

## When to use

Consent state must gate data processing reliably.

## Inputs

Consent records; processing purposes; systems.

## Steps

1. Model consent per purpose, not one global flag
2. Timestamp and version consent text accepted
3. Propagate withdrawal to all processing systems
4. Prove processing jobs check consent before use
5. Audit historical processing against consent at that time

## Output

Consent system with withdrawal propagation proof.

## Quality checks

- Per-purpose
- withdrawal propagates
- jobs enforce

## Limits

Consent banner without backend enforcement is decoration.
