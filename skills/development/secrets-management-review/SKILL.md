---
name: secrets-management-review
description: "Use when: Secrets may live in code, logs, or overly broad access."
license: MIT
---

# Secrets Management Review

## When to use

Secrets may live in code, logs, or overly broad access.

## Inputs

Secret inventory; vault tooling; access lists.

## Steps

1. Scan repo history and logs for leaked secrets
2. Rotate anything ever committed; deletion is not enough
3. Move secrets to vault with per-service least privilege
4. Set rotation schedule and break-glass procedure
5. Alert on secret-scanning findings in CI

## Output

Secrets inventory with rotation and access fixes.

## Quality checks

- Leaked secrets rotated
- least privilege applied
- scanning in CI

## Limits

Removing a secret from HEAD leaves it in history forever.
