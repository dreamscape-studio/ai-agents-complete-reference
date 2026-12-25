---
name: webassembly-rust-js-interop
description: "Use when: WASM module integration with JS host is fragile."
license: MIT
---

# WebAssembly Rust Js Interop

Category: languages

## When to use

WASM module integration with JS host is fragile. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Exported functions
- Memory sharing
- Bundler

## Steps

1. Define narrow ABI: numbers and pointers, not rich objects.
2. Pass strings via memory with length prefixes and UTF-8 encode.
3. Free allocations from JS side with exported dealloc function.
4. Use wasm-bindgen generated types instead of hand-rolled glue.
5. Measure instantiation time; compile streaming where supported.
6. Fallback to JS implementation when WASM unavailable.

## Outputs

- Stable WASM-JS boundary with memory discipline.

## Limits and pitfalls

- Memory growth detaches ArrayBuffers; re-acquire views after grow.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
