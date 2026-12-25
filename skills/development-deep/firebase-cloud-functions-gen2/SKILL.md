---
name: firebase-cloud-functions-gen2
description: "Use when: Firebase Cloud Functions Gen2 backend logic."
license: MIT
---

# Firebase Cloud Functions Gen2

Category: cloud

## When to use

Firebase Cloud Functions Gen2 backend logic. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Triggers auth/firestore/https
- Regions

## Steps

1. Callable functions with auth context validation.
2. Firestore triggers idempotent with event ID checks.
3. Region colocated with database for latency.
4. Secrets via Secret Manager params defineSecret.
5. Emulator suite local testing all triggers.
6. Min instances only for latency-critical endpoints.

## Outputs

- Gen2 functions with emulator-tested triggers.

## Limits and pitfalls

- Trigger loops when function writes triggering collection.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
