---
name: csrf-protection-design
description: "Use when: State-changing requests may be forged cross-site."
license: MIT
---

# CSRF Protection Design

## When to use

State-changing requests may be forged cross-site.

## Inputs

Auth mechanism; state-changing endpoints; SameSite support.

## Steps

1. Prefer SameSite cookies plus token for sensitive actions
2. Verify Origin/Referer as additional layer
3. Exempt only true public APIs with bearer auth
4. Test forged request from cross-origin page
5. Audit GET endpoints that mutate state

## Output

CSRF defenses verified by forged-request test.

## Quality checks

- Tokens on sensitive actions
- GET mutations eliminated
- test passes

## Limits

Bearer-token APIs are not CSRF-immune if tokens ride in cookies.
