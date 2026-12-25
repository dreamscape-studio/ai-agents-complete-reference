# State Management Plan

**Category:** Coding

## Purpose

Decide where state lives before it spreads everywhere.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan state management for a [APP_TYPE] app built with [STACK]. Main screens and data: [SCREENS_AND_DATA]. Classify each piece of state as server, client, URL, or form state; say what tool or pattern fits each; and name the state most likely to cause bugs if duplicated.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A state map by category with tooling choices and duplication risks.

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
| `[APP_TYPE]` | for example dashboard or e-commerce |
| `[STACK]` | framework and libraries |
| `[SCREENS_AND_DATA]` | screens and the data each needs |

## Expected output

A state map by category with tooling choices and duplication risks.

## Tips and variants

- If two components can disagree, one of them should not own the state.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
