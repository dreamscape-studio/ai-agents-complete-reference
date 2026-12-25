---
name: go-context-cancellation
description: "Use when: Go requests keep working after clients disconnect."
license: MIT
---

# Go Context Cancellation

Category: languages

## When to use

Go requests keep working after clients disconnect. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Handler chain
- Downstream calls
- Db queries

## Steps

1. Derive request context with timeout at the handler boundary.
2. Pass ctx as first parameter everywhere; never store it in structs.
3. Use ctx.Err checks in loops and select on ctx.Done in waits.
4. Ensure sql.DB queries use QueryContext variants.
5. Cancel background work with context.WithCancel and defer cancel().
6. Test by cancelling mid-request and asserting downstream abort.

## Outputs

- End-to-end cancellation from handler to database.

## Limits and pitfalls

- Ignoring ctx in a library call makes cancellation decorative.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
