# Database Schema Design

**Category:** Coding

## Purpose

Model data so common questions stay easy to answer.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a database schema for [SYSTEM] that must answer these questions: [QUESTIONS]. Expected scale: [SCALE]. Give tables with columns and types, primary and foreign keys, indexes justified by the questions, and note where you chose denormalisation and why. Flag anything that will hurt at ten times the scale.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A schema with keys, justified indexes, and scaling warnings.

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
| `[SYSTEM]` | what is being modelled |
| `[QUESTIONS]` | the main queries it must serve |
| `[SCALE]` | rows, users, growth rate |

## Expected output

A schema with keys, justified indexes, and scaling warnings.

## Tips and variants

- Write the five hardest queries first; the schema should fall out of them.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
