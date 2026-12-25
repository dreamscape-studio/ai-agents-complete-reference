---
name: go-interface-design
description: "Use when: Go interfaces are defined by producers and too large."
license: MIT
---

# Go Interface Design

Category: languages

## When to use

Go interfaces are defined by producers and too large. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Consumers
- Mock needs
- Package layout

## Steps

1. Define interfaces at the consumer with only methods used.
2. Accept interfaces, return concrete structs from constructors.
3. Keep interfaces to one to three methods following io.Reader style.
4. Verify compliance with var _ Interface = (*Impl)(nil) assertions.
5. Generate mocks with mockgen only where behaviour needs scripting.
6. Prefer real fakes for stateful dependencies like repositories.

## Outputs

- Small consumer-side interfaces with compile-time checks.

## Limits and pitfalls

- Interface pollution makes refactoring harder, not easier.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
