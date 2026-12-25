# Poster Layout

**Category:** Design

## Purpose

Design a poster readable from across the street.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a poster layout for [EVENT_OR_MESSAGE] aimed at [AUDIENCE], displayed at [LOCATION]. Text available: [TEXT]. Specify hierarchy (what reads at 10 metres, 3 metres, 1 metre), layout grid, colour and contrast choices, image treatment, and print specifications. Provide the exact wording hierarchy and what to cut if space is tight.

How to work:
1. Start from the user's task and the hierarchy it demands.
2. Specify sizes, spacing, colour values, and states precisely enough to build from.
3. Check accessibility: contrast, target size, focus, and text scaling.

Output format:
A hierarchy-first poster spec with print details.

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
| `[EVENT_OR_MESSAGE]` | poster purpose |
| `[AUDIENCE]` | passers-by |
| `[LOCATION]` | where displayed |
| `[TEXT]` | available copy |

## Expected output

A hierarchy-first poster spec with print details.

## Tips and variants

- One message per poster; details belong on the landing page or flyer back.
- Variant: ask for a mobile-first version and a desktop version separately; ordering decisions differ.
