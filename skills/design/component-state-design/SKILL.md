---
name: component-state-design
description: "Use when designing all interactive states of a component so developers never guess."
license: MIT
---

# Component State Design

## When to use

Buttons, inputs, or cards behave inconsistently across a product.

## Inputs

- Component list
- Brand palette
- Interaction patterns
- Accessibility requirements

## Steps

1. For each component design default, hover, focus, active, disabled, and loading states
2. Make focus visible without relying on colour alone
3. Keep size stable across states to prevent layout shift
4. Specify transitions and timing briefly
5. Present states in a matrix for handoff

## Output

A state matrix per component with specifications.

## Quality checks

- Every interactive component has all six states
- Focus is clearly visible
- No state changes component size

## Limits

- Hover does not exist on touch
- Never hide essential actions behind hover
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
