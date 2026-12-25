# Algorithm Choice

**Category:** Coding

## Purpose

Pick an algorithm by constraints, not by fashion.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I need to solve [PROBLEM]. Input size and shape: [INPUT]. Constraints: [CONSTRAINTS]. Compare at least three approaches with time and memory complexity, implementation difficulty, and failure modes. Recommend one and show pseudocode, then state what change in constraints would flip the recommendation.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A comparison of approaches with a justified recommendation and pseudocode.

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
| `[PROBLEM]` | the task in plain terms |
| `[INPUT]` | size, distribution, update rate |
| `[CONSTRAINTS]` | latency, memory, accuracy needs |

## Expected output

A comparison of approaches with a justified recommendation and pseudocode.

## Tips and variants

- State whether data arrives once or streams; it changes everything.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
