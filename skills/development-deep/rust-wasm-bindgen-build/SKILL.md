---
name: rust-wasm-bindgen-build
description: "Use when: Shipping Rust to the browser via WebAssembly."
license: MIT
---

# Rust Wasm Bindgen Build

Category: languages

## When to use

Shipping Rust to the browser via WebAssembly. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Target browsers
- Js api surface
- Bundle budget

## Steps

1. Build with wasm-pack --target web and inspect generated JS glue.
2. Minimise exported functions; batch data across the boundary.
3. Use serde-wasm-bindgen for structured values instead of JSON strings.
4. Enable wasm-opt and measure .wasm size before and after.
5. Handle panics with console_error_panic_hook during development.
6. Test in real browsers; Node WASM support differs.

## Outputs

- Optimised WASM module with typed JS bindings.

## Limits and pitfalls

- Every JS-WASM crossing has cost; chatty APIs erase speed gains.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
