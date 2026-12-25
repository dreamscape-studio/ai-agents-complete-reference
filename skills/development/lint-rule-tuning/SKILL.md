---
name: lint-rule-tuning
description: "Use when: Lint noise buries real warnings or fights codebase style."
license: MIT
---

# Lint Rule Tuning

## When to use

Lint noise buries real warnings or fights codebase style.

## Inputs

Lint config; warning counts by rule; style decisions.

## Steps

1. Count warnings per rule; separate signal from style noise
2. Per noisy rule: fix, configure, or disable with reason
3. Auto-fix mechanical majority in isolated commit
4. Promote agreed rules to errors
5. Document rationale beside config

## Output

Trusted lint config with recorded rationale.

## Quality checks

- Warnings near zero
- disabled rules justified
- CI blocks new violations

## Limits

Never disable a correctness rule for convenience.
