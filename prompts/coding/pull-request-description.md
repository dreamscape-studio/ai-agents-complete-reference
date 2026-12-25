# Pull Request Description

**Category:** Coding

## Purpose

Write a PR description reviewers can actually review from.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a pull request description for [CHANGE]. Context: [CONTEXT]. Include: what changed and why, how to test it step by step, screenshots or outputs I should attach, risks and rollback plan, and anything deliberately left out. Keep it scannable with headings.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A structured PR description with test steps and rollback plan.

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
| `[CHANGE]` | the change in one or two sentences |
| `[CONTEXT]` | ticket, bug, or motivation |

## Expected output

A structured PR description with test steps and rollback plan.

## Tips and variants

- Reviewers review faster when the test steps are copy-pasteable.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
