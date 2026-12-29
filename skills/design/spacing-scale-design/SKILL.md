---
name: spacing-scale-design
description: "Use when defining a spacing scale so padding and gaps stop being guessed per screen."
license: MIT
---

# Spacing Scale Design

## When to use

Interfaces show random gaps and cramped or airy inconsistencies.

## Inputs

- Base unit preference
- Component density needs
- Platform conventions

## Steps

1. Pick a base unit, commonly 4 or 8 points
2. Build a scale with named steps from tight to section-level
3. Assign steps to use cases: icon gaps, card padding, section spacing
4. Audit existing screens and map stray values to the scale
5. Document the scale with visual examples

## Output

A named spacing scale with usage assignments.

## Quality checks

- Every gap in sample screens maps to a scale step
- Density feels consistent across screens
- Scale has few enough steps to memorise

## Limits

- Pixel-perfect values still need optical adjustment for some components
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
