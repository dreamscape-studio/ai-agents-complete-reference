---
name: git-branching-strategy
description: "Use when: Branching model causes merge pain or release confusion."
license: MIT
---

# Git Branching Strategy

## When to use

Branching model causes merge pain or release confusion.

## Inputs

Team size; release cadence; deployment model.

## Steps

1. Match model to release cadence: trunk-based vs release branches
2. Define branch protection and required checks
3. Short-lived branches; merge frequently to avoid divergence
4. Hotfix path defined before emergency
5. Document with diagram and examples

## Output

Branching model fitted to cadence with protections.

## Quality checks

- Hotfix path defined
- branch lifetime bounded
- protections on

## Limits

GitFlow for a continuously deployed web app adds ceremony only.
