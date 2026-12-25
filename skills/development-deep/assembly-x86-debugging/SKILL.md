---
name: assembly-x86-debugging
description: "Use when: Native crash needs assembly-level diagnosis."
license: MIT
---

# Assembly X86 Debugging

Category: languages

## When to use

Native crash needs assembly-level diagnosis. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Binary
- Core dump
- Symbols
- Calling convention

## Steps

1. Load core in gdb and inspect registers and backtrace first.
2. Disassemble around faulting instruction with objdump -d.
3. Check stack alignment and red zone violations in hand-written asm.
4. Verify System V argument registers rdi, rsi, rdx order.
5. Use watchpoints to catch memory corruption writers.
6. Compare optimised vs -O0 behaviour for undefined behaviour clues.

## Outputs

- Root cause located at instruction level.

## Limits and pitfalls

- Optimised code reorders; source lines mislead without debug info.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
