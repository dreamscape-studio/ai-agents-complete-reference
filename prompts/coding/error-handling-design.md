# Error Handling Design

**Category:** Coding

## Purpose

Design errors users understand and developers can debug.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design error handling for [FEATURE] in a [STACK] system. List the failure modes (validation, network, permission, conflict, unexpected), what the user sees for each, what gets logged with which identifiers, what is retried automatically, and what must never be retried. Include example messages.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A failure-mode table with user messages, logging, and retry rules.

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
| `[FEATURE]` | the feature or flow |
| `[STACK]` | technology in use |

## Expected output

A failure-mode table with user messages, logging, and retry rules.

## Tips and variants

- Write the user messages without the words error or invalid where you can.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
