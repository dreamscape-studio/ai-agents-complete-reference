---
name: api-authentication-api-keys-design
description: "Use when: API key system design for developer platform."
license: MIT
---

# API Authentication API Keys Design

Category: security

## When to use

API key system design for developer platform. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Clients
- Scopes
- Rotation
- Abuse

## Steps

1. Hash keys at rest; show secret once at creation.
2. Prefix keys for identification in logs and scanning.
3. Scopes per key least privilege; environment separation test/live.
4. Rotation overlap period with usage analytics per key.
5. Rate limits and quotas tied to key tier.
6. Revocation immediate with cache invalidation care.

## Outputs

- Developer API keys lifecycle complete.

## Limits and pitfalls

- Keys in URLs leak into logs; header only.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
