# README for a Project

**Category:** Coding

## Purpose

Write a README that gets a stranger running in minutes.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a README for [PROJECT], a [TYPE] built with [STACK]. Audience: [AUDIENCE]. Include: one-paragraph purpose, quick start with exact commands, configuration options in a table, common tasks, troubleshooting for the three likeliest failures, and licence note. Mark anything you cannot know as a bracketed placeholder for me.

How to work:
1. Restate the problem and constraints, and name your assumptions about the stack.
2. Prefer the smallest change that solves the problem; do not refactor unrelated code.
3. Show how the result is verified: tests, commands, or a worked example.

Output format:
A complete README with quick start, config table, and troubleshooting.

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
| `[PROJECT]` | name and what it does |
| `[TYPE]` | app, library, CLI, or service |
| `[STACK]` | languages and tools |
| `[AUDIENCE]` | who will use it |

## Expected output

A complete README with quick start, config table, and troubleshooting.

## Tips and variants

- Test the quick start on a clean machine or container before publishing.
- Variant: add 'explain only, no code yet' when you want to understand before changing anything.
