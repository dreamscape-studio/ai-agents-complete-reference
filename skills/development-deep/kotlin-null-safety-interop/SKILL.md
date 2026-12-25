---
name: kotlin-null-safety-interop
description: "Use when: Kotlin code crashes on Java platform types."
license: MIT
---

# Kotlin Null Safety Interop

Category: languages

## When to use

Kotlin code crashes on Java platform types. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Java dependencies
- Annotations
- Api boundaries

## Steps

1. Annotate Java APIs with @Nullable/@NonNull or wrap them.
2. Treat platform types T! as nullable until proven otherwise.
3. Replace !! with elvis, requireNotNull with message, or safe calls.
4. Use lateinit only for framework-injected fields with checks.
5. Audit Gson/Jackson deserialisation creating nulls in non-null fields.
6. Enable explicit API mode for libraries to surface nullability.

## Outputs

- Null-safe boundary between Kotlin and Java.

## Limits and pitfalls

- Reflection-based frameworks bypass Kotlin null checks at runtime.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
