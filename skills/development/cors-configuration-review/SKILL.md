---
name: cors-configuration-review
description: "Use when: CORS is either blocking legit clients or open to everyone."
license: MIT
---

# CORS Configuration Review

## When to use

CORS is either blocking legit clients or open to everyone.

## Inputs

Client origins; credential needs; API surface.

## Steps

1. Allowlist exact origins; never reflect arbitrary Origin with credentials
2. Scope allowed methods/headers to actual use
3. Set preflight cache sensibly
4. Separate public vs authenticated endpoint policies
5. Test from allowed and disallowed origins

## Output

Least-privilege CORS policy with origin tests.

## Quality checks

- No wildcard-with-credentials
- preflight correct
- disallowed origin blocked

## Limits

Wildcard CORS on authenticated API invites data theft.
