---
name: precommit-hooks-quality-gates
description: "Use when: Pre-commit hooks enforce formatting and basic checks."
license: MIT
---

# Precommit Hooks Quality Gates

Category: devtools

## When to use

Pre-commit hooks enforce formatting and basic checks. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Languages
- Formatters
- Linters
- Team tolerance

## Steps

1. Use pre-commit framework with pinned hook revisions.
2. Fast hooks locally; slow checks move to CI.
3. Formatters auto-fix; linters report only initially.
4. Secret scanning hook gitleaks on every commit.
5. Document bypass --no-verify policy for emergencies.
6. Run hooks in CI too; local hooks are optional by nature.

## Outputs

- Quality gates at commit and CI layers.

## Limits and pitfalls

- Slow hooks train developers to bypass them.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
