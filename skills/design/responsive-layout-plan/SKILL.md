---
name: responsive-layout-plan
description: "Use when planning how a layout adapts across phone, tablet, and desktop widths."
license: MIT
---

# Responsive Layout Plan

## When to use

A page must work at many screen sizes without separate designs.

## Inputs

- Content priority order
- Breakpoints that matter
- Navigation pattern
- Images and tables involved

## Steps

1. Design the narrow layout first with content in priority order
2. Add columns only when width genuinely helps reading
3. Decide how navigation collapses and tables scroll or stack
4. Set image crop rules per breakpoint
5. Test at widths between breakpoints, not only at them

## Output

A breakpoint plan with layout rules per range.

## Quality checks

- No horizontal scrolling at any width
- Priority content first on mobile
- Tables remain readable or scroll with fixed headers

## Limits

- Real device testing beats emulator-only checks for touch and text scaling
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
