---
name: color-contrast-check
description: "Use when verifying that text and interface colours meet contrast requirements."
license: MIT
---

# Color Contrast Check

## When to use

Designers or developers need pass/fail answers for colour pairs.

## Inputs

- Foreground and background colours
- Text sizes and weights
- Where each pair is used
- Target ratio

## Steps

1. Compute contrast ratios for every text/background pair
2. Apply 4.5:1 for body text and 3:1 for large text and icons
3. Adjust the failing colour minimally to preserve the palette
4. Recheck states: hover, disabled, placeholder, and focus
5. Record approved pairs in the palette document

## Output

A pair-by-pair pass/fail table with corrected colours.

## Quality checks

- Every pair measured, including states
- Corrections keep brand identity recognisable
- Results recorded where the team will find them

## Limits

- Contrast alone does not guarantee readability
- Size and weight matter too
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
