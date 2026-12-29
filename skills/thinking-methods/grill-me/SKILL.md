---
name: grill-me
description: "Before building anything ambiguous, run a relentless interview: scope, edge cases, failure modes, and acceptance criteria, until no important question is left guessed."
license: MIT
---

# Grill Me

Original wording of a well-known method; no third-party text copied.

## When to use
- A request that sounds clear but hides decisions: 'build a dashboard', 'add payments', 'make it faster'.
- Before estimating or committing to work whose cost depends on unstated choices.
- Not for: small well-defined tasks, or interrogating a person who already answered — read the record first.

## Steps
1. **Restate the request and your guess.** Show what you think was asked, so corrections are cheap.
2. **Interrogate in rounds.** Scope in/out, users and their worst case, data shapes, edge cases, failure behavior, limits, acceptance test. One round at a time, sharpest questions first.
3. **Force choices, offer defaults.** Every question carries a recommended answer, so 'yes' is a valid fast reply.
4. **Record decisions as they land.** A running decision list; anything undecided is named as an open risk, not silently assumed.
5. **Stop at buildable clarity.** You can write the acceptance criteria and the first slice without guessing. Then build.

## Output
Decision list: scope in/out, answered questions with chosen defaults, open risks named, acceptance criteria ready to build against.

## Limits
- Questions are a cost too; batch them, recommend answers, and never ask what the record already answers.
- If the owner says 'just decide', decide, record the assumption, and move.
