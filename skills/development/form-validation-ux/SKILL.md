---
name: form-validation-ux
description: "Use when: Forms frustrate users with late, vague, or lost-input errors."
license: MIT
---

# Form Validation UX

## When to use

Forms frustrate users with late, vague, or lost-input errors.

## Inputs

Form fields; validation rules; error analytics.

## Steps

1. Validate on blur/submit, not every keystroke
2. Place errors beside fields with fix instructions
3. Preserve input on server errors; focus first error
4. Summarize errors at top for long forms with anchor links
5. Distinguish format hints before entry from errors after

## Output

Form validation spec with error placement rules.

## Quality checks

- Input never lost
- first error focused
- messages instructive

## Limits

Red borders without text fail color-blind and screen-reader users.
