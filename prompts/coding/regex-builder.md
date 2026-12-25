# Regex Builder With Tests

**Category:** Coding

## Purpose

Get a pattern plus proof it matches what you intend.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a regular expression for [LANGUAGE_OR_TOOL] that matches [PATTERN_GOAL] and rejects [REJECT_EXAMPLES]. Provide the pattern, a part-by-part explanation, five strings that should match, five that should not, and note any catastrophic-backtracking risk.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
Pattern, explanation, and match and reject test sets.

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
| `[LANGUAGE_OR_TOOL]` | where the regex will run |
| `[PATTERN_GOAL]` | what must match, with examples |
| `[REJECT_EXAMPLES]` | near-misses that must not match |

## Expected output

Pattern, explanation, and match and reject test sets.

## Tips and variants

- Always supply reject examples; they define the pattern as much as matches do.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
