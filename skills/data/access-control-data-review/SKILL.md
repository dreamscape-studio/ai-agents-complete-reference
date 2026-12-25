---
name: access-control-data-review
description: "Use when: Dataset access broader than need; review and tighten."
license: MIT
---

# Access Control Data Review

## When to use

Dataset access broader than need; review and tighten.

## Inputs

Datasets; user/role access lists; sensitivity classes.

## Steps

1. List who/what can read each sensitive dataset
2. Compare against actual usage logs; revoke unused access
3. Replace individual grants with role-based groups
4. Set expiry/review cycle for exceptions
5. Alert on access grants to sensitive data

## Output

Access review with unused grants revoked.

## Quality checks

- Usage-based revocation
- role groups
- exceptions expire

## Limits

Access granted for a project and never removed accumulates risk.
