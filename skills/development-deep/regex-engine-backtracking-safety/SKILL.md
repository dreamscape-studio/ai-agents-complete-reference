---
name: regex-engine-backtracking-safety
description: "Use when: Regex patterns vulnerable to catastrophic backtracking."
license: MIT
---

# Regex Engine Backtracking Safety

Category: systems

## When to use

Regex patterns vulnerable to catastrophic backtracking. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Patterns
- Input sources
- Engine type

## Steps

1. Audit nested quantifiers (a+)+ patterns.
2. Use RE2 or linear-time engine for untrusted patterns.
3. Set match timeouts where engine supports.
4. Rewrite with possessive quantifiers or atomic groups.
5. Fuzz patterns with adversarial inputs timing matches.
6. Prefer parsing over regex for structured formats.

## Outputs

- Backtracking-safe pattern set.

## Limits and pitfalls

- Timeouts convert DoS into errors users still see.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
