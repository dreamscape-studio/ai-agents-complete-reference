---
name: secrets-scanning-git-history
description: "Use when: Secrets committed to git history need remediation."
license: MIT
---

# Secrets Scanning Git History

Category: security

## When to use

Secrets committed to git history need remediation. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Repos
- Secret types
- Rotation capability

## Steps

1. Scan history with gitleaks or trufflehog including old commits.
2. Rotate every exposed secret first; history rewrite second.
3. Rewrite history with git filter-repo and force-push coordinated.
4. Add pre-commit hooks and CI scanning to prevent recurrence.
5. Move secrets to vault with short-lived credentials.
6. Audit access logs for exposed credential usage.

## Outputs

- Rotated secrets and clean history with prevention.

## Limits and pitfalls

- Rewriting history does not un-leak cloned copies.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
