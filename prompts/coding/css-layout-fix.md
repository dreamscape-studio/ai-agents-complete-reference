# CSS Layout Fix

**Category:** Coding

## Purpose

Solve a layout problem with modern CSS and an explanation.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I need this layout: [LAYOUT_GOAL]. Current HTML and CSS: [CODE]. It breaks when [BREAKS_WHEN]. Give a fix using modern CSS (flexbox, grid, container queries as appropriate), explain why the old code failed, and note browser support for anything new you use.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A working layout fix with the root cause explained.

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
| `[LAYOUT_GOAL]` | the desired arrangement |
| `[CODE]` | current markup and styles |
| `[BREAKS_WHEN]` | viewport or content condition that breaks it |

## Expected output

A working layout fix with the root cause explained.

## Tips and variants

- Include the longest realistic content in your test, not lorem ipsum.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
