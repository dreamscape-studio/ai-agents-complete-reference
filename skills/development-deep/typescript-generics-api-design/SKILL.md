---
name: typescript-generics-api-design
description: "Use when: Generic TypeScript APIs infer unknown or overly wide types."
license: MIT
---

# TypeScript Generics API Design

Category: languages

## When to use

Generic TypeScript APIs infer unknown or overly wide types. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Call sites
- Desired inference
- Library consumers

## Steps

1. Place type parameters where inference flows from arguments, not return only.
2. Constrain with extends to the minimal structural shape.
3. Add const type parameter modifier for literal inference in TS 5+.
4. Use conditional types sparingly; test them with Expect<Equal<>> assertions.
5. Provide overloads when generics produce unreadable error messages.
6. Check declaration emit .d.ts reads cleanly for consumers.

## Outputs

- Generic API with inference tests and readable errors.

## Limits and pitfalls

- Over-clever conditional types slow tsc and confuse users.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
