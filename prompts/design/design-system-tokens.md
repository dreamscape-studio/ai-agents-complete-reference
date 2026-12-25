# Design System Tokens

**Category:** Design

## Purpose

Define tokens so design and code stay in sync.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Define design tokens for [PRODUCT] covering colour, spacing, typography, radius, and elevation. Current styles: [CURRENT_STYLES]. Propose token naming (primitive versus semantic), values, usage rules, dark-mode mapping, and how tokens are versioned and communicated to developers. Flag inconsistencies in current styles to resolve.

How to work:
1. Start from the user's task and the hierarchy it demands.
2. Specify sizes, spacing, colour values, and states precisely enough to build from.
3. Check accessibility: contrast, target size, focus, and text scaling.

Output format:
A token system with naming, semantics, and governance.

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
| `[PRODUCT]` | the product |
| `[CURRENT_STYLES]` | existing colours, fonts, spacing |

## Expected output

A token system with naming, semantics, and governance.

## Tips and variants

- Semantic names (surface, danger) survive rebrands; raw colour names do not.
- Variant: ask for a mobile-first version and a desktop version separately; ordering decisions differ.
