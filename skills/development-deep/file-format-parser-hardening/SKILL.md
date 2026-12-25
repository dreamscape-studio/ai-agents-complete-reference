---
name: file-format-parser-hardening
description: "Use when: Parser for untrusted file format must resist malformed input."
license: MIT
---

# File Format Parser Hardening

Category: systems

## When to use

Parser for untrusted file format must resist malformed input. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Format spec
- Parser code
- Fuzzing setup

## Steps

1. Validate lengths and offsets before allocation or seek.
2. Cap nesting depth and total expanded size (zip bombs).
3. Fuzz with libFuzzer/AFL and sanitizers continuously.
4. Return errors, never crash, on truncated files.
5. Test corpus of real files plus mutated variants.
6. Run parser sandboxed with resource limits where possible.

## Outputs

- Hardened parser with fuzz corpus.

## Limits and pitfalls

- Format specs have ambiguous corners attackers exploit.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
