# Legacy Code Map

**Category:** Coding

## Purpose

Map an unfamiliar codebase before touching it.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I inherited a [STACK] codebase. Its structure is: [STRUCTURE]. Entry points I know: [ENTRY_POINTS]. Produce a map: what each major part likely does, where business rules probably live, where data enters and leaves, the riskiest areas to change, and a reading order for my first week with questions to answer at each stop.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A codebase map with risk areas and a first-week reading plan.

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
| `[STACK]` | languages and frameworks |
| `[STRUCTURE]` | directory tree or file list |
| `[ENTRY_POINTS]` | main files, routes, or jobs |

## Expected output

A codebase map with risk areas and a first-week reading plan.

## Tips and variants

- Paste the directory tree, not the whole code, for a first map.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
