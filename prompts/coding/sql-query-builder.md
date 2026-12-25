# SQL Query From a Question

**Category:** Coding

## Purpose

Turn a plain-language question into correct, readable SQL.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a SQL query for [DIALECT] that answers: [QUESTION]. Tables and columns: [SCHEMA]. Use clear aliases and formatting, handle NULLs deliberately, and explain in plain language what each join and filter does. Warn me if the question is ambiguous and show the alternative interpretation.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A formatted query, a plain-language walkthrough, and ambiguity warnings.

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
| `[DIALECT]` | for example PostgreSQL or MySQL |
| `[QUESTION]` | the business question |
| `[SCHEMA]` | table and column definitions |

## Expected output

A formatted query, a plain-language walkthrough, and ambiguity warnings.

## Tips and variants

- Paste a few sample rows and the expected result to verify the logic.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
