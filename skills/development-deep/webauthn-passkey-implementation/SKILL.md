---
name: webauthn-passkey-implementation
description: "Use when: Passkey login implementation with WebAuthn."
license: MIT
---

# WebAuthn Passkey Implementation

Category: security

## When to use

Passkey login implementation with WebAuthn. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Relying party domain
- User accounts
- Fallback auth

## Steps

1. Registration ceremony attestation none for consumer apps.
2. Store credential public keys and sign counters server-side.
3. Discoverable credentials usernameless flow design.
4. Fallback recovery codes and alternative factor enrolment.
5. Cross-device passkey QR hybrid transport testing.
6. Verify origin and RP ID hash on every assertion.

## Outputs

- Passkey authentication with recovery path.

## Limits and pitfalls

- Account recovery weakness undermines passkey security.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
