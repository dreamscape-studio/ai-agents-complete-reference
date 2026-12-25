---
name: rust-axum-web-service
description: "Use when: Rust Axum service structure and extractors."
license: MIT
---

# Rust Axum Web Service

Category: backend

## When to use

Rust Axum service structure and extractors. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Routes
- State
- Auth
- Database pool

## Steps

1. Share state via State extractor with Arc where needed.
2. Custom extractors for authenticated user from headers.
3. Tower middleware layers for tracing, timeout, CORS.
4. Map errors to IntoResponse with problem JSON.
5. Validate payloads with validator crate in handlers.
6. Integration test with tower ServiceExt oneshot.

## Outputs

- Axum service with typed extractors.

## Limits and pitfalls

- Extractor order matters; body-consuming extractors last.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
