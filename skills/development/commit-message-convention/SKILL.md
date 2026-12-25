---
name: commit-message-convention
description: "Use when: History is unreadable; blame and bisect suffer."
license: MIT
---

# Commit Message Convention

## When to use

History is unreadable; blame and bisect suffer.

## Inputs

Repo history; tooling; release automation needs.

## Steps

1. Adopt format: type, scope, imperative summary, body for why
2. Enforce via commit lint in CI/hooks
3. Link issues where relevant
4. Squash or preserve history policy decided explicitly
5. Show good/bad examples in contributing guide

## Output

Commit convention enforced by tooling.

## Quality checks

- Lint enforced
- examples documented
- why captured in body

## Limits

Convention without enforcement lasts one week.
