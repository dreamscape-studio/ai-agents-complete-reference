# Wireframe Specification

**Category:** Design

## Purpose

Specify a wireframe a designer or developer can build.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Specify a wireframe for a [SCREEN_TYPE] screen in [PRODUCT]. Purpose: [PURPOSE]. Content available: [CONTENT]. List regions in priority order, elements per region, interactions, responsive behaviour between mobile and desktop, and states (loading, empty, error, success). Note what is deliberately excluded and why.

How to work:
1. Start from the user's task and the hierarchy it demands.
2. Specify sizes, spacing, colour values, and states precisely enough to build from.
3. Check accessibility: contrast, target size, focus, and text scaling.

Output format:
A buildable wireframe spec with states and responsive rules.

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
| `[SCREEN_TYPE]` | dashboard, checkout, profile, and so on |
| `[PRODUCT]` | the product |
| `[PURPOSE]` | screen goal |
| `[CONTENT]` | data and copy available |

## Expected output

A buildable wireframe spec with states and responsive rules.

## Tips and variants

- Priority order decides what survives small screens; choose it consciously.
- Variant: ask for a mobile-first version and a desktop version separately; ordering decisions differ.
