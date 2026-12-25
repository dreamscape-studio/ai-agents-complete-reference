---
name: compiler-llvm-pass-writing
description: "Use when: Custom LLVM optimisation or analysis pass needed."
license: MIT
---

# Compiler LLVM Pass Writing

Category: systems

## When to use

Custom LLVM optimisation or analysis pass needed. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Llvm version
- Ir patterns
- Pass manager

## Steps

1. Write pass as new pass manager plugin AnalysisInfoMixin.
2. Use IRBuilder and pattern matching with PatternMatch.h.
3. Preserve analyses correctly; invalidate when modifying.
4. Test with FileCheck lit tests on IR inputs.
5. Run opt with -passes and verify with -verify-each.
6. Benchmark compile time impact of pass.

## Outputs

- Tested LLVM pass with FileCheck coverage.

## Limits and pitfalls

- LLVM APIs change each release; pin version.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
