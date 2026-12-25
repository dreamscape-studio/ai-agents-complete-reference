---
name: c-memory-ownership-audit
description: "Use when: C codebase leaks and double-frees under error paths."
license: MIT
---

# C Memory Ownership Audit

Category: languages

## When to use

C codebase leaks and double-frees under error paths. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Allocation sites
- Error handling style
- Test coverage

## Steps

1. Document ownership per function: caller-frees or callee-frees.
2. Use goto cleanup pattern with single exit freeing in reverse order.
3. Run Valgrind memcheck and AddressSanitizer in CI.
4. Replace strcpy/sprintf with bounded variants and check returns.
5. Set pointers NULL after free to turn double-free into no-op.
6. Fuzz parsers with libFuzzer or AFL++ harness.

## Outputs

- Audited ownership with sanitizer-clean tests.

## Limits and pitfalls

- Sanitizers find executed paths only; error paths need forced-failure tests.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
