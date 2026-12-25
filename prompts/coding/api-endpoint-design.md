# API Endpoint Design

**Category:** Coding

## Purpose

Design an endpoint that clients can rely on.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a REST endpoint for [OPERATION] in a [DOMAIN] system. Specify method and path, request fields with types and validation, success and error responses with status codes, pagination or filtering if it returns a list, authentication expectations, and one example request and response. Note idempotency behaviour.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A complete endpoint contract with examples and error shapes.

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
| `[OPERATION]` | what the endpoint does |
| `[DOMAIN]` | the product area, for example orders or bookings |

## Expected output

A complete endpoint contract with examples and error shapes.

## Tips and variants

- Design the error responses first; clients live with them longest.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
