---
name: mobile-biometric-auth
description: "Use when: Adding Face ID or fingerprint unlock safely."
license: MIT
---

# Mobile Biometric Auth

Category: mobile

## When to use

Adding Face ID or fingerprint unlock safely. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Threat model
- Key storage
- Fallback policy

## Steps

1. Gate keychain/keystore keys with biometric access control.
2. Store refresh token encrypted, unlock key via biometrics.
3. Fallback to PIN after biometric failure limits.
4. Invalidate keys when biometric enrolment changes.
5. Never send biometric data to server; local unlock only.
6. Test enrolment change and lockout scenarios on device.

## Outputs

- Biometric unlock with enrolment invalidation.

## Limits and pitfalls

- Biometrics convenience is not equivalent to password authentication.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
