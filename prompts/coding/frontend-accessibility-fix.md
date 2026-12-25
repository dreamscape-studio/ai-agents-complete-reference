# Frontend Accessibility Fix

**Category:** Coding

## Purpose

Fix accessibility problems in a component properly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review this [FRAMEWORK] component for accessibility against WCAG 2.2 AA: [CODE]. Check semantics, labels, focus order and visibility, keyboard operation, colour contrast assumptions, and screen-reader announcements. Give the fixed code and explain each change in one line.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
Fixed component code with each accessibility change explained.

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
| `[FRAMEWORK]` | for example React, Vue, or plain HTML |
| `[CODE]` | the component markup and styles |

## Expected output

Fixed component code with each accessibility change explained.

## Tips and variants

- Test with keyboard only afterwards; it reveals what checklists miss.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
