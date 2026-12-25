# Explain This Code

**Category:** Coding

## Purpose

Understand unfamiliar code at the level you actually need.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Explain the code below to a [LEVEL] developer. Cover: what it does overall in two sentences, how data flows through it, the three trickiest lines and why they are written that way, and any side effects or hidden assumptions. Code: [CODE]

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A layered explanation from purpose down to tricky lines and assumptions.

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
| `[LEVEL]` | for example beginner, or experienced but new to this stack |
| `[CODE]` | the code to explain |

## Expected output

A layered explanation from purpose down to tricky lines and assumptions.

## Tips and variants

- Ask follow-ups about one function at a time rather than the whole file again.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
