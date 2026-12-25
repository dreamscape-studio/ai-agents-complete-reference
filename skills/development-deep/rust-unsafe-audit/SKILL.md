---
name: rust-unsafe-audit
description: "Use when: Unsafe Rust blocks need justification and proof."
license: MIT
---

# Rust Unsafe Audit

Category: languages

## When to use

Unsafe Rust blocks need justification and proof. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Unsafe blocks
- Ffi boundaries
- Safety invariants

## Steps

1. List every unsafe block with the invariant it relies on.
2. Wrap raw pointers in safe abstractions with documented preconditions.
3. Run Miri on tests exercising unsafe code paths.
4. Use cargo geiger to measure unsafe surface across dependencies.
5. Add debug_assert checks for alignment and null before dereference.
6. Fuzz FFI boundaries with cargo-fuzz and AddressSanitizer.

## Outputs

- Audited unsafe blocks each with stated invariants.

## Limits and pitfalls

- Unsafe code that passes tests can still be UB; Miri coverage is partial.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
