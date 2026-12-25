---
name: gdpr-data-subject-requests-engineering
description: "Use when: GDPR erasure and export requests engineering implementation."
license: MIT
---

# Gdpr Data Subject Requests Engineering

Category: security

## When to use

GDPR erasure and export requests engineering implementation. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Data stores inventory
- Identity verification
- Retention

## Steps

1. Inventory personal data per system and processor.
2. Export pipeline assembling user data machine-readable format.
3. Erasure cascading deletes with tombstones for backups expiry.
4. Legal hold exceptions documented per request.
5. Verify requester identity proportionately before disclosure.
6. Track request deadlines 30 days with workflow tooling.

## Outputs

- DSAR/erasure workflows meeting GDPR timelines.

## Limits and pitfalls

- Backups and logs complicate erasure; document expiry approach.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
