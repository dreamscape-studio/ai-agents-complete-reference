---
name: git-worktree-parallel-branches
description: "Use when: Working multiple branches without stashing chaos."
license: MIT
---

# Git Worktree Parallel Branches

Category: devtools

## When to use

Working multiple branches without stashing chaos. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Repo
- Branches
- Build artifacts per tree

## Steps

1. Add worktree per branch with git worktree add path branch.
2. Keep node_modules or venv separate per worktree.
3. Remove worktrees cleanly and prune stale registrations.
4. Share git config; hooks run per worktree checkout.
5. Avoid same branch checked out twice error by design.
6. Script worktree creation with env file copying.

## Outputs

- Parallel branches without stash juggling.

## Limits and pitfalls

- Worktrees share stash and reflogs confusingly.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
