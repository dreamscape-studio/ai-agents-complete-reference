# Debug This Error

**Category:** Coding

## Purpose

Find the root cause of an error instead of guessing fixes.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I get this error: [ERROR]. The relevant code is: [CODE]. Environment: [ENVIRONMENT]. Explain the most likely root cause, how to confirm it with one check, and the smallest fix. Then list two other possible causes and what evidence would rule each in or out. Do not rewrite unrelated code.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A ranked diagnosis, one confirming check, and a minimal fix.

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
| `[ERROR]` | full error message and stack trace |
| `[CODE]` | the smallest code that triggers it |
| `[ENVIRONMENT]` | language, version, framework, operating system |

## Expected output

A ranked diagnosis, one confirming check, and a minimal fix.

## Tips and variants

- A minimal reproduction you can paste beats a whole project dump every time.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
