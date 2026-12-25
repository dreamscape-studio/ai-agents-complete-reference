# Convert Code Between Languages

**Category:** Coding

## Purpose

Port code idiomatically, not word for word.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Convert the code below from [SOURCE_LANGUAGE] to [TARGET_LANGUAGE], idiomatically for the target. Preserve behaviour including error cases. After the code, list every place where the languages differ in a way that forced a decision, and flag anything with no direct equivalent. Code: [CODE]

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
Idiomatic converted code plus a list of forced decisions and gaps.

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
| `[SOURCE_LANGUAGE]` | original language |
| `[TARGET_LANGUAGE]` | destination language |
| `[CODE]` | the code to convert |

## Expected output

Idiomatic converted code plus a list of forced decisions and gaps.

## Tips and variants

- Ask for equivalent tests in the target language to prove the port.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
