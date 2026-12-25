---
name: zig-comptime-generics
description: "Use when: Zig generic data structures with comptime types."
license: MIT
---

# Zig Comptime Generics

Category: languages

## When to use

Zig generic data structures with comptime types. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Zig version
- Allocator strategy
- Target platforms

## Steps

1. Pass types as comptime parameters returning struct types.
2. Explicit allocators everywhere; test with std.testing.allocator leak detection.
3. Error unions with errdefer cleanup on partial init.
4. Use @TypeOf and type info reflection sparingly for serialization.
5. Cross-compile with zig build -Dtarget for release matrix.
6. Run zig fmt and safety-checked Debug builds in CI.

## Outputs

- Comptime-generic Zig library leak-tested.

## Limits and pitfalls

- Comptime metaprogramming errors can be cryptic; add compile errors with messages.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
