---
name: fish-shell-scripting
description: "Use when: writing or maintaining code in Fish Shell Scripting, especially functions, abbreviations, universal variables, and event handlers."
license: MIT
---

# Fish Shell Scripting

Category: languages-frameworks

## When to use

Writing or maintaining code in Fish Shell Scripting, especially functions, abbreviations, universal variables, and event handlers.

## Inputs

Existing codebase or new project goal, runtime or compiler version, editor tooling, and test expectations.

## Steps

1. Set up the toolchain for Fish Shell Scripting and pin versions so builds are reproducible for the whole team.
2. Learn the idioms around functions, abbreviations, universal variables, and event handlers from small examples before writing production code in an unfamiliar style.
3. Structure the project with clear modules, a formatter, and a linter from the first commit.
4. Write tests alongside the first feature, including error paths the type system cannot catch.
5. Handle errors explicitly in the language's idiomatic way instead of swallowing failures.
6. Document build, test, and run commands in the README and verify them from a clean checkout.

## Outputs

A formatted, tested project with pinned toolchain and documented build commands.

## Limits and pitfalls

Transliterating another language's habits into Fish Shell Scripting produces unmaintainable code; follow its idioms and community style, and check library maintenance before depending on it.
