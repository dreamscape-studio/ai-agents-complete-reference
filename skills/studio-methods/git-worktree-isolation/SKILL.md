---
license: MIT
name: git-worktree-isolation
description: "Each lane in its own Git worktree: parallel branches, clean merge, cleanup after."
---

# Git Worktree Isolation

Original wording of an idea adopted from obra/superpowers (using-git-worktrees) (MIT): https://github.com/obra/superpowers
No third-party text copied; attribution kept per licence.

## When to use
Each lane in its own Git worktree: parallel branches, clean merge, cleanup after.

## Steps
1. One worktree per lane from a documented clean point.
2. Green tests in the worktree before work.
3. Work and commit from the worktree only.
4. Merge after review/tests; conflicts resolved in worktree.
5. Remove worktree and branch after merge; record it.

## Output
Isolated lanes and a clean merge.

## Limits
- A forgotten worktree is silent debt.
- Source and licence: obra/superpowers (using-git-worktrees) — MIT — https://github.com/obra/superpowers (idea adopted, wording original).
