---
name: chunk-pr
description: "Use when: A large pull request, branch, or commit range should be split into smaller merge-safe PRs."
license: MIT
---

# Chunk Pull Request

- Source: mostafa-drz/claude-skills (`chunk-pr`)
- Author: mostafa-drz
- Licence: MIT
- Source URL: https://github.com/mostafa-drz/claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

A large pull request, branch, or commit range should be split into smaller merge-safe PRs.

## Inputs

Branch/commit range, diff statistics, dependencies between changes, CI constraints.

## Steps

1. Inventory changed files and group them by concern: refactor, feature, tests, docs, generated files.
2. Order groups dependency-first so each PR builds and tests green on its own.
3. Keep each chunk to one concern with a reviewable size; isolate risky or mechanical changes.
4. Write per-PR title, summary, risk, and test plan; note stacking order and merge sequence.
5. Flag changes that cannot be split safely and explain why instead of forcing a split.

## Outputs

Ordered PR plan with file groups, dependencies, summaries, risks, and test plans.

## Limits and pitfalls

Propose first; do not rewrite published history or force-push without explicit approval. Generated files travel with their generator change.
