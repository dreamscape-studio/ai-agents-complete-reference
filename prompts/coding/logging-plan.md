# Logging Plan

**Category:** Coding

## Purpose

Log what you will need at 3 a.m., not everything.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a logging plan for [SYSTEM]. Key operations: [OPERATIONS]. Specify log levels and when each is used, structured fields every entry carries, events that must always be logged, data that must never be logged, and three example log lines. Include how logs help answer: what happened to request X?

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A logging plan with levels, fields, never-log list, and examples.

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
| `[SYSTEM]` | the application or service |
| `[OPERATIONS]` | the important actions it performs |

## Expected output

A logging plan with levels, fields, never-log list, and examples.

## Tips and variants

- Never log secrets or personal data; redaction after the fact is too late.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
