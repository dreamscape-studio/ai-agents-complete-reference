# CI Pipeline Design

**Category:** Coding

## Purpose

Design a pipeline that catches real problems fast.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a CI pipeline for a [STACK] project hosted on [PLATFORM]. Include stages in order (lint, test, build, security scan, deploy), what runs on pull requests versus main, caching strategy, how secrets are handled, and target durations. Explain what failure at each stage should block.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A staged pipeline design with triggers, caching, and blocking rules.

Quality checks before you finish:
- Edge cases, empty inputs, and error paths are handled, not only the happy path.
- No secrets, credentials, or personal data appear in code or examples.
- Behaviour changes are stated explicitly, with the tests that prove them.

Constraints:
- Never invent library APIs; if unsure of a function, say so and show how to check the documentation.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[STACK]` | languages and frameworks |
| `[PLATFORM]` | for example GitHub Actions or GitLab CI |

## Expected output

A staged pipeline design with triggers, caching, and blocking rules.

## Tips and variants

- A pipeline nobody trusts gets bypassed; keep it fast and flake-free.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
