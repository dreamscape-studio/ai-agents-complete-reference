---
name: component-api-design
description: "Use when: Reusable UI component needs a clean props/events interface."
license: MIT
---

# Component API Design

## When to use

Reusable UI component needs a clean props/events interface.

## Inputs

Use cases; design system conventions; accessibility needs.

## Steps

1. List variants from real usage, not imagined flexibility
2. Prefer composition (slots/children) over boolean prop explosion
3. Type props strictly; invalid combos unrepresentable
4. Forward accessibility attributes deliberately
5. Document examples for each variant and state

## Output

Component API with documented variants.

## Quality checks

- Boolean props justified
- invalid states unrepresentable
- a11y attributes handled

## Limits

A component configurable for everything is usable for nothing.
