---
name: design-token-export-pipeline
description: "Use when: exporting tokens to CSS variables and platform formats."
license: MIT
---

# Design Token Export Pipeline

Category: design

## When to use

Reach for this skill when the work calls for exporting tokens to CSS variables and platform formats. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Brief: audience, surfaces, sizes, brand constraints
- Existing brand assets, fonts, and licences
- Accessibility targets (contrast, target size)

## Steps

1. Write the brief first: audience, surfaces, exact sizes, and non-negotiables.
2. Set up foundations before screens: grids, styles or tokens, and reusable components.
3. Build the core deliverable around exporting tokens to CSS variables and platform formats.
4. Verify a token change rebuilds all platform outputs at real sizes, including the smallest viewport or a printed proof.
5. Run an accessibility pass: contrast, focus order, alt text, and touch targets.
6. Package the handoff with named layers/components, exported assets, and usage notes.

## Outputs

- Editable source file with named components
- Exported assets at each required size
- Short usage/handoff notes

## Limits

- Tool version differences can break files; note the version used.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
