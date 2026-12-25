# Migration Plan

**Category:** Coding

## Purpose

Move systems or data without a big-bang gamble.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan a migration from [CURRENT] to [TARGET] for [SYSTEM]. Constraints: [CONSTRAINTS]. Give phases with entry and exit criteria, how data is verified at each phase, rollback triggers and steps, downtime expectations, and the riskiest step with its mitigation. Prefer reversible steps.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A phased, reversible migration plan with verification and rollback.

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
| `[CURRENT]` | current system or version |
| `[TARGET]` | destination |
| `[SYSTEM]` | what is migrating |
| `[CONSTRAINTS]` | downtime, budget, deadlines |

## Expected output

A phased, reversible migration plan with verification and rollback.

## Tips and variants

- Rehearse the rollback, not only the migration.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
