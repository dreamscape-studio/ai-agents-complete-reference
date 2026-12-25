---
name: lua-embedding-sandbox
description: "Use when: Embedding Lua scripts safely in a host application."
license: MIT
---

# Lua Embedding Sandbox

Category: languages

## When to use

Embedding Lua scripts safely in a host application. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Host language
- Script trust level
- Api surface

## Steps

1. Create separate lua_State per tenant or script.
2. Remove os, io and debug libraries from sandbox environment.
3. Set instruction count hook to stop infinite loops.
4. Cap memory with custom allocator accounting.
5. Expose narrow host API table instead of whole objects.
6. Test sandbox escapes: metatable tricks, string.dump, loadstring.

## Outputs

- Sandboxed Lua with CPU and memory limits.

## Limits and pitfalls

- Sandboxing is defence in depth, not a security boundary alone.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
