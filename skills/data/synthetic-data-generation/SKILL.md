---
name: synthetic-data-generation
description: "Use when: Realistic fake data needed for testing/sharing without privacy risk."
license: MIT
---

# Synthetic Data Generation

## When to use

Realistic fake data needed for testing/sharing without privacy risk.

## Inputs

Real data profile; use case fidelity needs; privacy bar.

## Steps

1. Decide fidelity needs: schema only vs statistical realism
2. Generate with rules/model preserving key correlations
3. Validate synthetic vs real distributions and relationships
4. Check no real records memorized/regurgitated
5. Label synthetic clearly in all environments

## Output

Synthetic dataset with fidelity validation.

## Quality checks

- Correlations preserved as needed
- memorization checked
- labeled

## Limits

Synthetic data too close to real leaks privacy; too fake breaks tests.
