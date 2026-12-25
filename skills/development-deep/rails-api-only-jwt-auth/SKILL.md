---
name: rails-api-only-jwt-auth
description: "Use when: Rails API-only app JWT authentication design."
license: MIT
---

# Rails API Only JWT Auth

Category: backend

## When to use

Rails API-only app JWT authentication design. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Clients
- Token lifetime
- Revocation needs

## Steps

1. Devise-JWT or custom with refresh rotation.
2. Denylist strategy for logout revocation.
3. Authorisation Pundit policies per resource.
4. Serializers Alba or jsonapi-serializer consistent format.
5. Rate limit login endpoints Rack::Attack.
6. Request specs covering auth failure modes.

## Outputs

- Rails API JWT auth with revocation.

## Limits and pitfalls

- JWT in localStorage XSS exposure; consider cookies.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
