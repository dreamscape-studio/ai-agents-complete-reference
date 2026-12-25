---
name: sampling-strategy-design
description: "Use when: Full data is too large or biased; sample must represent population."
license: MIT
---

# Sampling Strategy Design

## When to use

Full data is too large or biased; sample must represent population.

## Inputs

Population frame; strata; precision needs.

## Steps

1. Define target population and sampling frame gaps
2. Stratify by variables tied to outcome
3. Size sample from required margin of error
4. Weight back to population where strata oversampled
5. Document seed and method for reproducibility

## Output

Sampling plan with weights and precision statement.

## Quality checks

- Frame gaps named
- weights computed
- seed recorded

## Limits

Convenience samples dressed as representative mislead decisions.
