---
name: modal-dialog-pattern
description: "Use when: Dialogs need consistent behavior: dismissal, stacking, forms inside."
license: MIT
---

# Modal Dialog Pattern

## When to use

Dialogs need consistent behavior: dismissal, stacking, forms inside.

## Inputs

Dialog use cases; design system; accessibility rules.

## Steps

1. Decide modal vs non-modal vs page per use case
2. Define dismissal: escape, backdrop, explicit buttons
3. Handle nested dialogs and z-index scale
4. Warn on unsaved changes when dismissing form dialogs
5. Announce dialog title/purpose to assistive tech

## Output

Dialog pattern spec with dismissal rules.

## Quality checks

- Escape/backdrop behavior consistent
- unsaved-change guard
- announced correctly

## Limits

Modal for everything trains users to dismiss without reading.
