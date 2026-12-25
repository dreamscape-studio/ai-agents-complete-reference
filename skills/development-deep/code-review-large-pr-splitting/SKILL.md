---
name: code-review-large-pr-splitting
description: "Use when: Huge pull requests block review quality."
license: MIT
---

# Code Review Large Pr Splitting

Category: devtools

## When to use

Huge pull requests block review quality. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Change scope
- Dependencies between parts

## Steps

1. Split by layer: schema, backend, frontend, tests enablement.
2. Feature-flag incomplete paths to merge safely in pieces.
3. Stacked PRs with clear base branch chain.
4. Each PR independently revertible and green in CI.
5. Mechanical refactors separate from behaviour changes.
6. Reviewer guidance: reading order in PR description.

## Outputs

- Stack of reviewable PRs replacing mega-PR.

## Limits and pitfalls

- Stacked PRs need rebase discipline when base changes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
