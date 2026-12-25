---
name: formatter-setup
description: "Use when: Formatting debates pollute diffs and reviews."
license: MIT
---

# Formatter Setup

## When to use

Formatting debates pollute diffs and reviews.

## Inputs

Ecosystem formatter options; editor configs; CI.

## Steps

1. Pick ecosystem-standard formatter over custom style
2. Format whole repo in one logic-free commit
3. CI verifies only, never rewrites; document format-on-save
4. Exclude generated/vendored files
5. Record decision to end style arguments

## Output

Uniform formatting enforced by tooling.

## Quality checks

- One isolated format commit
- CI check passes
- generated files excluded

## Limits

Never mix mass-format with functional changes.
