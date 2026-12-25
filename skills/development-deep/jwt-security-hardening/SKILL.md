---
name: jwt-security-hardening
description: "Use when: JWT implementation vulnerabilities in auth system."
license: MIT
---

# JWT Security Hardening

Category: security

## When to use

JWT implementation vulnerabilities in auth system. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Token issuance
- Verification
- Key management

## Steps

1. Pin allowed algorithms; reject none and key confusion.
2. Validate iss, aud, exp, nbf on every verification.
3. Short access token lifetime with rotating refresh tokens.
4. Store refresh tokens hashed server-side with reuse detection.
5. Rotate signing keys via kid and JWKS overlap period.
6. Never put sensitive data in payload; it is only encoded.

## Outputs

- Hardened JWT lifecycle with rotation.

## Limits and pitfalls

- Revoking stateless JWTs needs denylist or short lifetimes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
