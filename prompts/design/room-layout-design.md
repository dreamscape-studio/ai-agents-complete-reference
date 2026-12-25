# Room Layout Design

**Category:** Design

## Purpose

Lay out a room around how it is actually used.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a layout for a [ROOM_TYPE] of size [DIMENSIONS] used for [ACTIVITIES] by [OCCUPANTS]. Existing furniture: [FURNITURE]. Budget for additions: [BUDGET]. Provide zones, furniture placement reasoning, traffic flow, lighting layers, storage solutions, and two layout options with trade-offs. Note measurements to verify before buying anything.

How to work:
1. Start from the user's task and the hierarchy it demands.
2. Specify sizes, spacing, colour values, and states precisely enough to build from.
3. Check accessibility: contrast, target size, focus, and text scaling.

Output format:
Two reasoned layout options with lighting and storage plans.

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
| `[ROOM_TYPE]` | bedroom, office, living room |
| `[DIMENSIONS]` | room size and features |
| `[ACTIVITIES]` | main uses |
| `[OCCUPANTS]` | who uses it |
| `[FURNITURE]` | what you own |
| `[BUDGET]` | spending limit |

## Expected output

Two reasoned layout options with lighting and storage plans.

## Tips and variants

- Measure doorways and stairs before ordering furniture, always.
- Variant: ask for a mobile-first version and a desktop version separately; ordering decisions differ.
