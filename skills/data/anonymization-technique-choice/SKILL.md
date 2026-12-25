---
name: anonymization-technique-choice
description: "Use when: Sharing data needs privacy protection matched to re-identification risk."
license: MIT
---

# Anonymization Technique Choice

## When to use

Sharing data needs privacy protection matched to re-identification risk.

## Inputs

Dataset; sharing context; quasi-identifiers.

## Steps

1. Identify direct identifiers and quasi-identifier combos
2. Choose technique: generalization, suppression, k-anonymity, differential privacy
3. Measure utility loss for intended analysis
4. Test re-identification via linkage simulation
5. Document residual risk for recipients

## Output

Anonymization plan with risk/utility measurement.

## Quality checks

- Quasi-identifiers analyzed
- utility measured
- residual risk stated

## Limits

Removing names only does not anonymize.
