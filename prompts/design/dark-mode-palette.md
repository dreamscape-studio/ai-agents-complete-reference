# Dark Mode Palette

**Category:** Design

## Purpose

Design dark mode as its own system, not inverted colours.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a dark mode palette for [PRODUCT] whose light palette is [LIGHT_PALETTE]. Provide background elevation levels, surface and border colours, text hierarchy colours with contrast checks, accent adjustments for dark backgrounds, image and shadow treatment, and rules for charts and status colours. Warn against pure black and pure white pitfalls.

How to work:
1. Start from the user's task and the hierarchy it demands.
2. Specify sizes, spacing, colour values, and states precisely enough to build from.
3. Check accessibility: contrast, target size, focus, and text scaling.

Output format:
A complete dark palette with elevation and contrast rules.

Quality checks before you finish:
- The primary action or message is unmistakable at a glance and at small size.
- Empty, loading, and error states are designed, not forgotten.
- Choices are justified by user needs, not decoration.

Constraints:
- Respect licensing for fonts, images, and icons, and note rights to confirm before production.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[PRODUCT]` | app or site |
| `[LIGHT_PALETTE]` | current light colours |

## Expected output

A complete dark palette with elevation and contrast rules.

## Tips and variants

- Elevation in dark mode comes from lightness, not shadows.
- Variant: ask for a mobile-first version and a desktop version separately; ordering decisions differ.
