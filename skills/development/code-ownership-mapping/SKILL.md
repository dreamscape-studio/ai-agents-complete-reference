---
name: code-ownership-mapping
description: "Use when: Nobody knows who owns modules; reviews and incidents stall."
license: MIT
---

# Code Ownership Mapping

## When to use

Nobody knows who owns modules; reviews and incidents stall.

## Inputs

Repo structure; commit history; team roster.

## Steps

1. Derive ownership from history plus team confirmation
2. Encode in CODEOWNERS per path
3. Balance load; avoid single-person ownership of critical paths
4. Route reviews and alerts by ownership
5. Review map quarterly as teams change

## Output

Ownership map encoded and load-balanced.

## Quality checks

- CODEOWNERS active
- bus-factor risks flagged
- review cadence set

## Limits

Ownership file nobody updates routes to departed people.
