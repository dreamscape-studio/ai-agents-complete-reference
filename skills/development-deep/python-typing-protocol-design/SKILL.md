---
name: python-typing-protocol-design
description: "Use when: Duck-typed Python interfaces need static checking without inheritance."
license: MIT
---

# Python Typing Protocol Design

Category: languages

## When to use

Duck-typed Python interfaces need static checking without inheritance. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Call sites
- Mypy or pyright config
- Runtime isinstance needs

## Steps

1. Define typing.Protocol with only methods callers actually invoke.
2. Add @runtime_checkable only if isinstance checks are truly required.
3. Use TypeVar with bound or contravariant parameters for callback protocols.
4. Run pyright strict on the package and fix Any leaks at boundaries.
5. Provide a fake implementation in tests proving structural conformance.
6. Document which protocol methods may raise and which must be idempotent.

## Outputs

- Typed protocol plus conforming fakes and clean type check.

## Limits and pitfalls

- Protocols cannot enforce semantics; contract tests still needed.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
