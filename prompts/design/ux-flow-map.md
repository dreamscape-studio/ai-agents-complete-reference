# UX Flow Map

**Category:** Design

## Purpose

Map a user flow including errors and dead ends.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Map the user flow for [TASK] in a [PRODUCT_TYPE]. Starting point: [ENTRY]. Include happy path steps, decision points, error and empty states, permission or payment interruptions, exit and resume behaviour, and success confirmation. For each step note what the user needs to know and what the system must remember.

How to work:
1. Start from the user's task and the hierarchy it demands.
2. Specify sizes, spacing, colour values, and states precisely enough to build from.
3. Check accessibility: contrast, target size, focus, and text scaling.

Output format:
A complete flow map covering errors, exits, and resume.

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
| `[TASK]` | the goal users pursue |
| `[PRODUCT_TYPE]` | app or site type |
| `[ENTRY]` | where users start |

## Expected output

A complete flow map covering errors, exits, and resume.

## Tips and variants

- Design the error paths first; happy paths design themselves.
- Variant: ask for a mobile-first version and a desktop version separately; ordering decisions differ.
