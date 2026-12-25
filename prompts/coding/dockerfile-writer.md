# Dockerfile Writer

**Category:** Coding

## Purpose

Containerise an app small, safe, and reproducibly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a Dockerfile for a [STACK] application that runs [START_COMMAND] and listens on [PORT]. Use a multi-stage build, a non-root user, pinned base image versions, and a health check. Explain each layer choice and give the build and run commands plus a .dockerignore suggestion.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A production-minded Dockerfile with explanations and commands.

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
| `[STACK]` | runtime and framework |
| `[START_COMMAND]` | how the app starts |
| `[PORT]` | the port it serves on |

## Expected output

A production-minded Dockerfile with explanations and commands.

## Tips and variants

- Pin versions; latest is a future surprise, not a version.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
