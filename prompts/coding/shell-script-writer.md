# Shell Script Writer

**Category:** Coding

## Purpose

Write a safe, idempotent shell script for a routine job.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a [SHELL] script that [TASK]. Requirements: [REQUIREMENTS]. It must fail loudly on error, be safe to run twice, log what it did with timestamps, support a dry-run flag, and never delete anything without an explicit guard. Explain how to test it safely first.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A guarded, idempotent script with dry-run and testing instructions.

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
| `[SHELL]` | for example bash on Linux or PowerShell |
| `[TASK]` | the job to automate |
| `[REQUIREMENTS]` | paths, inputs, constraints |

## Expected output

A guarded, idempotent script with dry-run and testing instructions.

## Tips and variants

- Run the dry-run on a copy of real data before trusting it.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
