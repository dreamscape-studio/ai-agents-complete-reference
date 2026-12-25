# UI Screen Critique

**Category:** Design

## Purpose

Critique a screen by task success, not decoration.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Critique this interface screen: [SCREEN_DESCRIPTION]. User task: [TASK]. Evaluate visual hierarchy, clarity of the primary action, spacing and alignment, text readability, error prevention, and consistency with platform conventions for [PLATFORM]. Rank issues by impact on task success and propose specific fixes, including exact copy changes.

How to work:
1. Start from the user's task and the hierarchy it demands.
2. Specify sizes, spacing, colour values, and states precisely enough to build from.
3. Check accessibility: contrast, target size, focus, and text scaling.

Output format:
A ranked critique with concrete fixes and copy changes.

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
| `[SCREEN_DESCRIPTION]` | layout, elements, copy |
| `[TASK]` | what users must do |
| `[PLATFORM]` | web, iOS, Android, desktop |

## Expected output

A ranked critique with concrete fixes and copy changes.

## Tips and variants

- Describe the screen honestly, including the parts you dislike.
- Variant: ask for a mobile-first version and a desktop version separately; ordering decisions differ.
