---
name: nim-metaprogramming-macros
description: "Use when: Nim macros and templates for DSL design."
license: MIT
---

# Nim Metaprogramming Macros

Category: languages

## When to use

Nim macros and templates for DSL design. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Nim version
- Dsl goals
- Compile-time needs

## Steps

1. Prefer templates before macros; macros only for AST transforms.
2. Quote do blocks with hygienic symbol generation gensym.
3. Type-check macro output with getType diagnostics.
4. Keep macro expansion readable via expandMacros debugging.
5. Test DSL error messages for misuse cases.
6. Document generated code shape for maintainers.

## Outputs

- Nim DSL with hygienic macros.

## Limits and pitfalls

- Macro-heavy APIs hide control flow from readers.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
