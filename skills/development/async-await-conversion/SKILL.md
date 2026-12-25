---
name: async-await-conversion
description: "Use when: Callback/promise chains obscure flow and error handling."
license: MIT
---

# Async Await Conversion

## When to use

Callback/promise chains obscure flow and error handling.

## Inputs

Callback modules; callers; runtime support.

## Steps

1. Find chains where sequencing/branching/try-catch clarifies
2. Convert leaf functions first, keep signatures compatible
3. Replace nesting with awaited calls, single error path
4. Preserve parallelism for independent calls
5. Test unhandled-rejection behavior with failing dependencies

## Output

Linear async code, concurrency preserved.

## Quality checks

- No nesting left in scope
- errors propagate once
- parallel calls not serialized

## Limits

Leave event-emitter/streaming APIs callback-shaped.
