---
name: button-system-design
description: "Use when defining button hierarchy, sizes, and labels across a product."
license: MIT
---

# Button System Design

## When to use

Screens have competing or unclear actions.

## Inputs

- Action types in the product
- Brand colours
- Platform conventions
- Destructive actions present

## Steps

1. Define primary, secondary, tertiary, and destructive styles
2. Set sizes and padding for touch targets
3. Write label rules: verb first, specific, no generic OK
4. Decide icon-plus-text spacing and alignment
5. Show correct and incorrect usage examples

## Output

A button system specification with label rules.

## Quality checks

- One primary button per view
- Labels describe the outcome
- Destructive actions are visually distinct and confirmed

## Limits

- Colour alone must not signal danger
- Pair with label and confirmation
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
