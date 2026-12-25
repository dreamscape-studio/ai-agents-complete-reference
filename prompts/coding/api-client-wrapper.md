# API Client Wrapper

**Category:** Coding

## Purpose

Wrap a third-party API so failures are handled once, well.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a client wrapper in [LANGUAGE] for the [API_NAME] API, covering these operations: [OPERATIONS]. Handle authentication, timeouts, retries with backoff only where safe, rate-limit responses, and typed errors callers can act on. Show the public interface and one usage example.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A wrapper design with interface, resilience rules, and usage example.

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
| `[LANGUAGE]` | implementation language |
| `[API_NAME]` | the service being wrapped |
| `[OPERATIONS]` | endpoints you need |

## Expected output

A wrapper design with interface, resilience rules, and usage example.

## Tips and variants

- Check the provider's terms and rate limits before designing retries.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
