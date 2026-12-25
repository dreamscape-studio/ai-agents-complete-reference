# Security Review of Code

**Category:** Coding

## Purpose

Check code for the vulnerabilities that actually get exploited.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review the code below for security issues in a [CONTEXT] application. Check input validation, injection, authentication and authorisation, secrets handling, unsafe deserialisation, and error messages that leak detail. For each issue: severity, exploit sketch in plain terms, and a fix. Code: [CODE]

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
Severity-ranked issues with plain-language exploit sketches and fixes.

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
| `[CONTEXT]` | for example public web app or internal tool |
| `[CODE]` | the code to review |

## Expected output

Severity-ranked issues with plain-language exploit sketches and fixes.

## Tips and variants

- This complements, never replaces, proper security testing and review.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
