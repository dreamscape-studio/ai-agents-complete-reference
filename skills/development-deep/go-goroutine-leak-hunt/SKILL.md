---
name: go-goroutine-leak-hunt
description: "Use when: Go service goroutine count climbs until memory exhausts."
license: MIT
---

# Go Goroutine Leak Hunt

Category: languages

## When to use

Go service goroutine count climbs until memory exhausts. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Pprof endpoint
- Channel usage
- Context propagation

## Steps

1. Capture goroutine profile via /debug/pprof/goroutine?debug=2.
2. Group stacks to find goroutines blocked on channel send or receive.
3. Propagate context.Context into every blocking select.
4. Use errgroup with context so first error cancels siblings.
5. Set timeouts on http.Client and database queries.
6. Add goleak to tests to catch leaks in CI.

## Outputs

- Leak source stack identified and fixed with regression test.

## Limits and pitfalls

- Goroutines blocked forever look idle; count alone does not locate them.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
