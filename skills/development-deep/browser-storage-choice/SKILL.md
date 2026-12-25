---
name: browser-storage-choice
description: "Use when: Choosing localStorage, IndexedDB, cookies or Cache API."
license: MIT
---

# Browser Storage Choice

Category: frontend

## When to use

Choosing localStorage, IndexedDB, cookies or Cache API. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Data size
- Sensitivity
- Offline needs
- Expiry

## Steps

1. Cookies only for server-needed small values with HttpOnly where possible.
2. localStorage for small non-sensitive preferences, synchronous cost noted.
3. IndexedDB via idb wrapper for structured offline data.
4. Cache API for request/response pairs managed by service worker.
5. Encrypt sensitive at-rest data or avoid storing it client-side.
6. Handle quota exceeded and private-mode exceptions.

## Outputs

- Storage choice per data class documented.

## Limits and pitfalls

- localStorage is readable by any XSS; never store tokens there.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
