---
name: git-rebase-interactive-cleanup
description: "Use when: Cleaning commit history before merging feature branch."
license: MIT
---

# Git Rebase Interactive Cleanup

Category: devtools

## When to use

Cleaning commit history before merging feature branch. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Branch commits
- Target branch
- Shared status

## Steps

1. Fetch and rebase onto updated main resolving conflicts early.
2. Interactive rebase squash fixups with autosquash markers.
3. Reword commits to explain why, not just what.
4. Never rebase shared or merged history others based work on.
5. Force-push with --force-with-lease only.
6. Verify diff against main unchanged in content after cleanup.

## Outputs

- Clean linear history ready for review.

## Limits and pitfalls

- Rewriting history invalidates review comments anchors.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
