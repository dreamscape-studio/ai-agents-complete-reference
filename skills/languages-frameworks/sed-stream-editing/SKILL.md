---
name: sed-stream-editing
description: "Use when: writing or maintaining code in Sed Stream Editing, especially address ranges, substitution flags, hold space, and in-place edits."
license: MIT
---

# Sed Stream Editing

Category: languages-frameworks

## When to use

Writing or maintaining code in Sed Stream Editing, especially address ranges, substitution flags, hold space, and in-place edits.

## Inputs

Existing codebase or new project goal, runtime or compiler version, editor tooling, and test expectations.

## Steps

1. Set up the toolchain for Sed Stream Editing and pin versions so builds are reproducible for the whole team.
2. Learn the idioms around address ranges, substitution flags, hold space, and in-place edits from small examples before writing production code in an unfamiliar style.
3. Structure the project with clear modules, a formatter, and a linter from the first commit.
4. Write tests alongside the first feature, including error paths the type system cannot catch.
5. Handle errors explicitly in the language's idiomatic way instead of swallowing failures.
6. Document build, test, and run commands in the README and verify them from a clean checkout.

## Outputs

A formatted, tested project with pinned toolchain and documented build commands.

## Limits and pitfalls

Transliterating another language's habits into Sed Stream Editing produces unmaintainable code; follow its idioms and community style, and check library maintenance before depending on it.
