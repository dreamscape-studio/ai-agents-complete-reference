---
name: address-standardization
description: "Use when: Addresses need consistent format for matching and mailing."
license: MIT
---

# Address Standardization

## When to use

Addresses need consistent format for matching and mailing.

## Inputs

Address samples; country coverage; reference data.

## Steps

1. Parse into components: street, city, region, postal, country
2. Standardize abbreviations and directional prefixes
3. Validate postal codes against city/region reference
4. Score match confidence; queue low scores for review
5. Keep original address untouched beside standardized

## Output

Standardized addresses with confidence scores.

## Quality checks

- Components parsed
- postal validated
- low-confidence queued

## Limits

Standardization without confidence scores hides bad parses.
