---
name: firestore-data-modeling-rules
description: "Use when: Firestore app data model and security rules."
license: MIT
---

# Firestore Data Modeling Rules

Category: databases

## When to use

Firestore app data model and security rules. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Collections
- Queries
- Offline needs
- Auth model

## Steps

1. Denormalise for query shapes; avoid deep subcollection chains.
2. Composite indexes declared in firestore.indexes.json.
3. Security rules validate auth uid ownership and field types.
4. Test rules with Firebase emulator unit tests.
5. Batch writes and transactions for counters via distributed counter pattern.
6. Offline persistence enabled with conflict awareness.

## Outputs

- Firestore model with tested security rules.

## Limits and pitfalls

- Firestore query limitations surprise SQL-trained developers.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
