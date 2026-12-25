---
name: phone-number-normalization
description: "Use when: Phone numbers in many formats need one canonical form."
license: MIT
---

# Phone Number Normalization

## When to use

Phone numbers in many formats need one canonical form.

## Inputs

Number samples; country assumptions; validation library.

## Steps

1. Parse with country context; never assume one country silently
2. Store E.164 canonical plus original
3. Validate length/prefix per country plan
4. Flag invalid and extension-bearing numbers separately
5. Dedupe on canonical form only

## Output

E.164 numbers with invalid flagged.

## Quality checks

- Country assumption explicit
- extensions handled
- dedupe on canonical

## Limits

Stripping non-digits destroys country codes and extensions.
