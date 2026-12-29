---
name: card-component-design
description: "Use when designing content cards for lists, grids, and dashboards."
license: MIT
---

# Card Component Design

## When to use

Repeated content items need a consistent container.

## Inputs

- Content fields per card
- Actions available
- Grid or list context
- Image presence

## Steps

1. Rank card fields: image, title, meta, action
2. Fix image aspect ratio and text truncation rules
3. Decide whole-card click versus explicit buttons
4. Design loading skeleton and empty variants
5. Test with longest titles and missing images

## Output

A card specification with variants and truncation rules.

## Quality checks

- Cards align in grids despite varying content
- Missing images do not break layout
- Click targets are obvious

## Limits

- Avoid nesting interactive elements inside clickable cards
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
