# Write Unit Tests

**Category:** Coding

## Purpose

Cover the cases that break, not only the happy path.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write unit tests in [FRAMEWORK] for the code below. Cover the happy path, boundary values, empty and null inputs, error paths, and one case that would catch a likely future regression. Name each test by the behaviour it proves. Code: [CODE]

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A test file with behaviour-named tests across happy, boundary, and error cases.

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
| `[FRAMEWORK]` | test framework and language |
| `[CODE]` | the code under test |

## Expected output

A test file with behaviour-named tests across happy, boundary, and error cases.

## Tips and variants

- Ask which test it would delete last; that is usually the one that matters.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
