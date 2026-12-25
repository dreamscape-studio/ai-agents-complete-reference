# Colour Palette Design

**Category:** Design

## Purpose

Build a palette that works as a system, not swatches.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a colour palette for [PROJECT] with mood [MOOD] for [AUDIENCE]. Provide primary, secondary, accent, and neutral colours with hex values, usage proportions, text-on-background combinations that pass contrast guidelines, dark-mode adjustments if relevant, and colours to avoid with reasons. Ground choices in the project's context, not trends alone.

How to work:
1. Start from the user's task and the hierarchy it demands.
2. Specify sizes, spacing, colour values, and states precisely enough to build from.
3. Check accessibility: contrast, target size, focus, and text scaling.

Output format:
A complete palette system with contrast-safe pairings.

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
| `[PROJECT]` | brand, site, or product |
| `[MOOD]` | desired feeling |
| `[AUDIENCE]` | who sees it |

## Expected output

A complete palette system with contrast-safe pairings.

## Tips and variants

- Check every text combination for contrast before committing.
- Variant: ask for a mobile-first version and a desktop version separately; ordering decisions differ.
