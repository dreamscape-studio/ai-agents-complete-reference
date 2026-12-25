# Code Review

**Category:** Coding

## Purpose

Get a review focused on correctness and risk, not taste.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review the diff or code below as a senior [STACK] engineer. Prioritise: correctness bugs, security issues, data loss risks, performance traps, then readability. For each finding give severity, the exact line or snippet, why it matters, and a concrete fix. Say explicitly if a category has no findings. Code: [CODE]

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
Findings grouped by severity with fixes, and explicit all-clear categories.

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
| `[STACK]` | language and framework |
| `[CODE]` | the diff or files to review |

## Expected output

Findings grouped by severity with fixes, and explicit all-clear categories.

## Tips and variants

- Tell it what the change is supposed to do; review without intent misses logic bugs.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
