---
name: dark-mode-theming
description: "Use when: Dark mode needs systematic tokens, not inverted colors."
license: MIT
---

# Dark Mode Theming

## When to use

Dark mode needs systematic tokens, not inverted colors.

## Inputs

Design tokens; brand palette; contrast requirements.

## Steps

1. Define semantic tokens: surface, text, border, accent roles
2. Map light/dark values per token; test contrast pairs
3. Respect system preference with manual override
4. Check images, charts, and shadows in dark context
5. Persist preference without flash of wrong theme

## Output

Token-based theming with contrast-verified pairs.

## Quality checks

- Contrast passes both modes
- no theme flash
- override persists

## Limits

Pure black backgrounds with pure white text strain eyes; use near tones.
