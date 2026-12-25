---
name: rails-active-record-callbacks
description: "Use when: Rails callbacks create hidden side effects and slow tests."
license: MIT
---

# Rails Active Record Callbacks

Category: backend

## When to use

Rails callbacks create hidden side effects and slow tests. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Models
- Callback chains
- Service objects

## Steps

1. Move side effects like emails to service objects or jobs.
2. Keep callbacks for data normalisation only.
3. Use after_commit for anything external to transaction.
4. Replace callback chains with explicit workflow objects.
5. Test models without stubbing callbacks globally.
6. Audit before_save returning false halting chains silently.

## Outputs

- Explicit workflows with minimal callbacks.

## Limits and pitfalls

- Callbacks fire in console and migrations too, surprising operators.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
