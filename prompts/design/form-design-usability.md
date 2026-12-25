# Form Design for Usability

**Category:** Design

## Purpose

Design forms people complete without errors or dread.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a form for [PURPOSE] collecting [FIELDS] from [USERS] on [DEVICE]. Specify field order and grouping, label and hint copy, input types and autocomplete attributes, validation timing and error message wording, progress indication if long, and what to remove or make optional. Include accessibility requirements per field.

How to work:
1. Start from the user's task and the hierarchy it demands.
2. Specify sizes, spacing, colour values, and states precisely enough to build from.
3. Check accessibility: contrast, target size, focus, and text scaling.

Output format:
A field-by-field form spec with error copy and accessibility notes.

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
| `[PURPOSE]` | what the form achieves |
| `[FIELDS]` | data collected |
| `[USERS]` | who fills it |
| `[DEVICE]` | mobile, desktop, both |

## Expected output

A field-by-field form spec with error copy and accessibility notes.

## Tips and variants

- Every field costs completions; justify each one or cut it.
- Variant: ask for a mobile-first version and a desktop version separately; ordering decisions differ.
