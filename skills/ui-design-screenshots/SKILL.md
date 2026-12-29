---
name: ui-design-screenshots
description: Design and review interfaces with real screenshots at device size, simple surface over deep features. Use for any screen a user will see.
license: MIT
---

# UI Design with Screenshots

## When to use
App screens, web pages, dashboards, design-system components.

## Steps
1. Fix the identity first: colors, type, spacing scale — one design system, reused everywhere.
2. Simple surface, depth underneath: the first screen shows the few things most users need; advanced options fold away.
3. Design every state: empty, loading, error, success, and long-content overflow.
4. Render at real device width (for example 390px phone) and screenshot before/after each change.
5. Review the screenshots yourself: crowding, contrast, tap targets, text truncation, RTL where relevant.
6. A reviewer who did not build it inspects the screenshots; reading code is not visual review.
7. Ship only screens that passed visual review at real size.

## Outputs
Screenshots per screen and state, design tokens, numbered visual defects and their fixes.

## Limits
A mockup is a target, not the product. Claim "looks like the design" only from a screenshot of the running app.

## Example
Team-home screen → navy/gold tokens, 390px screenshot, empty-state and error-state shots, reviewer defects fixed and re-shot.
