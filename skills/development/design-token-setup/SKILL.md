---
name: design-token-setup
description: "Use when: Colors/spacing/typography values are copy-pasted across codebase."
license: MIT
---

# Design Token Setup

## When to use

Colors/spacing/typography values are copy-pasted across codebase.

## Inputs

Design source; platforms consuming tokens; build tooling.

## Steps

1. Inventory raw values; cluster near-duplicates
2. Name tokens semantically by role, not appearance
3. Generate platform outputs from single source
4. Version tokens; deprecate old names gradually
5. Lint against raw values in components

## Output

Token pipeline from single source to platforms.

## Quality checks

- Raw values linted out
- semantic names
- outputs generated not hand-edited

## Limits

Naming tokens blue-500 everywhere recreates the problem.
