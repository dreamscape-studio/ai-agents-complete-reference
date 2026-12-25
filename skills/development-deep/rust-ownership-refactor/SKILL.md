---
name: rust-ownership-refactor
description: "Use when: Rust borrow checker fights a design copied from GC languages."
license: MIT
---

# Rust Ownership Refactor

Category: languages

## When to use

Rust borrow checker fights a design copied from GC languages. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Data model
- Lifetimes in signatures
- Clone hot spots

## Steps

1. Identify who owns each value; replace shared mutability with message passing.
2. Use indices into a Vec arena instead of Rc<RefCell> webs.
3. Shorten lifetimes by splitting structs into owned and borrowed views.
4. Clone only at boundaries and measure with cargo flamegraph if hot.
5. Prefer iterators over index loops to satisfy borrow rules naturally.
6. Run clippy with pedantic lints selectively on refactored modules.

## Outputs

- Ownership-clean design without Rc cycles or excess clones.

## Limits and pitfalls

- Fighting the borrow checker signals design, not syntax, problems.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
