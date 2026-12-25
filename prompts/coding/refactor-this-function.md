# Refactor This Function

**Category:** Coding

## Purpose

Improve readability without changing behaviour.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Refactor the function below for readability. Constraints: [CONSTRAINTS]. Behaviour must not change, including edge cases and error handling. Show the refactored code, then list each change and why it helps, and name the tests that would prove behaviour is unchanged. Code: [CODE]

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
Refactored code, a change list with reasons, and the tests that prove equivalence.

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
| `[CONSTRAINTS]` | style guide, language version, or things to avoid |
| `[CODE]` | the function to refactor |

## Expected output

Refactored code, a change list with reasons, and the tests that prove equivalence.

## Tips and variants

- Run the existing tests before and after; refactoring without tests is just editing.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
