---
name: python-dataclasses-vs-pydantic
description: "Use when: Choosing between dataclasses and Pydantic for domain models."
license: MIT
---

# Python Dataclasses Vs Pydantic

Category: languages

## When to use

Choosing between dataclasses and Pydantic for domain models. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Input trust level
- Serialisation needs
- Performance budget

## Steps

1. Use dataclasses with slots=True for trusted internal value objects.
2. Use Pydantic BaseModel at API boundaries where validation errors must be structured.
3. Set model_config frozen=True for hashable config objects.
4. Avoid mutable defaults; use field(default_factory=list) in both libraries.
5. Benchmark model creation if millions of instances are built per request.
6. Write round-trip serialisation tests for dates, Decimals and nested models.

## Outputs

- Model choice documented with validation behaviour tested.

## Limits and pitfalls

- Pydantic v1 and v2 APIs differ sharply; pin the major version.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
