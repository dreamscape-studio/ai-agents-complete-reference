---
name: csrf-token-design
description: "Use when: State-changing endpoints lack CSRF protection."
license: MIT
---

# CSRF Token Design

Category: security

## When to use

State-changing endpoints lack CSRF protection. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Auth type cookie vs bearer
- Frameworks
- Samesite

## Steps

1. SameSite=Lax or Strict cookies as first layer.
2. Synchroniser tokens for forms when cookies authenticate.
3. Custom header requirement for API fetch calls.
4. Verify Origin/Referer on sensitive POSTs as defence in depth.
5. Exempt bearer-token APIs correctly; CSRF needs ambient auth.
6. Test cross-site form POST rejection.

## Outputs

- CSRF-protected state changes.

## Limits and pitfalls

- GET endpoints must never mutate state regardless of tokens.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
