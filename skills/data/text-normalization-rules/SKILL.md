---
name: text-normalization-rules
description: "Use when: Free-text fields vary in case, spacing, punctuation, accents."
license: MIT
---

# Text Normalization Rules

## When to use

Free-text fields vary in case, spacing, punctuation, accents.

## Inputs

Text column samples; matching needs; language(s).

## Steps

1. Define normalization per purpose: matching vs display
2. Unicode-normalize; decide accent folding by language
3. Collapse whitespace; standardize punctuation variants
4. Preserve original alongside normalized
5. Test on known duplicate pairs

## Output

Normalization rules with original preserved.

## Quality checks

- Duplicate pairs now match
- display text untouched
- language rules stated

## Limits

Aggressive normalization merges distinct entities (e.g., names differing by accent).
