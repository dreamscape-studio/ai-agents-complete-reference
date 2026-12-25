# Optimise Performance

**Category:** Coding

## Purpose

Speed up code based on where time actually goes.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
This [LANGUAGE] code is slow: [CODE]. Symptom: [SYMPTOM]. First explain where time most likely goes and how to measure it, then give the highest-impact optimisation, its expected effect, and any correctness or readability trade-off. Do not micro-optimise before the algorithmic question is settled.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A measurement plan, the main optimisation, and its trade-offs.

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
| `[LANGUAGE]` | programming language |
| `[CODE]` | the slow code |
| `[SYMPTOM]` | timings, input sizes, where it hurts |

## Expected output

A measurement plan, the main optimisation, and its trade-offs.

## Tips and variants

- Profile before and after; an unmeasured optimisation is a guess with confidence.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
