# Accessibility Design Audit

**Category:** Design

## Purpose

Audit a design for accessibility before build.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Audit this design for accessibility: [DESIGN_DESCRIPTION]. Product type: [PRODUCT]. Check contrast, touch target sizes, focus visibility, text scaling, motion sensitivity, colour-only meaning, form labels and errors, and heading structure. Rank fixes by user impact and cite the WCAG criterion each relates to in plain language.

How to work:
1. Start from the user's task and the hierarchy it demands.
2. Specify sizes, spacing, colour values, and states precisely enough to build from.
3. Check accessibility: contrast, target size, focus, and text scaling.

Output format:
A ranked accessibility audit with criteria explained plainly.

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
| `[DESIGN_DESCRIPTION]` | screens, colours, components |
| `[PRODUCT]` | app or site |

## Expected output

A ranked accessibility audit with criteria explained plainly.

## Tips and variants

- Fixing in design costs a fraction of fixing in code.
- Variant: ask for a mobile-first version and a desktop version separately; ordering decisions differ.
