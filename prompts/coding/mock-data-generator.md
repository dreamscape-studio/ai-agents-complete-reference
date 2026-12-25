# Mock Data Generator

**Category:** Coding

## Purpose

Generate realistic test data that exposes edge cases.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Generate [COUNT] records of mock data for [ENTITY] with fields [FIELDS], as [FORMAT]. Make it realistic and varied: include edge cases such as very long names, missing optional fields, boundary dates, and duplicate-looking values. No real people's data. Explain how to regenerate more with a script.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
Realistic mock data with deliberate edge cases and a regeneration method.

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
| `[COUNT]` | how many records |
| `[ENTITY]` | what each record represents |
| `[FIELDS]` | field names and types |
| `[FORMAT]` | JSON, CSV, or SQL inserts |

## Expected output

Realistic mock data with deliberate edge cases and a regeneration method.

## Tips and variants

- Edge cases in mock data find bugs that clean data hides.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
