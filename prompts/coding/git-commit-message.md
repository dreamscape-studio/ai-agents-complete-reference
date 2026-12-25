# Git Commit Message

**Category:** Coding

## Purpose

Write commit messages future you will thank you for.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a commit message for this change: [CHANGE_SUMMARY]. Diff or file list: [DIFF]. Use a subject line under 72 characters in imperative mood, then a body explaining why the change was needed and any risk or follow-up. Offer two subject-line options if the change spans two concerns, and say if it should be split.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A commit message with subject, why-focused body, and split advice if needed.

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
| `[CHANGE_SUMMARY]` | what changed and why |
| `[DIFF]` | the diff or changed files |

## Expected output

A commit message with subject, why-focused body, and split advice if needed.

## Tips and variants

- If the message needs the word and twice, the commit probably should split.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
