---
name: categorical-encoding-choice
description: "Use when: Categorical variables need encoding suited to model and cardinality."
license: MIT
---

# Categorical Encoding Choice

## When to use

Categorical variables need encoding suited to model and cardinality.

## Inputs

Categories; model type; cardinality; ordinality.

## Steps

1. Check true ordinality before label encoding
2. One-hot for low cardinality; target/frequency for high with leakage care
3. Handle unseen categories at inference
4. Keep encoding mapping versioned with model
5. Compare encoding impact via validation, not habit

## Output

Encoding choice justified per variable.

## Quality checks

- Ordinality verified
- unseen handled
- leakage avoided in target encoding

## Limits

Label-encoding nominal categories invents false ordering.
