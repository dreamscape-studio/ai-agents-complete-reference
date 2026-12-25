---
name: rust-error-handling-thiserror
description: "Use when: Rust error types are strings or panics in library code."
license: MIT
---

# Rust Error Handling Thiserror

Category: languages

## When to use

Rust error types are strings or panics in library code. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Library vs binary boundary
- Error sources

## Steps

1. Define thiserror enums in libraries with #[from] conversions.
2. Use anyhow with context in binaries for reporting chains.
3. Never unwrap on user input; reserve expect for invariants with messages.
4. Implement Send and Sync bounds so errors cross async tasks.
5. Test error Display output stability if users parse messages.
6. Map errors to exit codes or HTTP status at the outermost layer.

## Outputs

- Typed library errors plus contextual binary reporting.

## Limits and pitfalls

- Exposing internal error enums in public API is a semver commitment.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
