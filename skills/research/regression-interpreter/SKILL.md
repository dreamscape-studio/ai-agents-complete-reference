---
name: regression-interpreter
description: "Use when regression output needs correct, plain-language interpretation."
license: MIT
---

# Regression Interpreter

Original skill written for this reference collection. No external source text is reproduced.

## When to use

Use when regression output needs correct, plain-language interpretation. Skip it when a neighboring skill matches the task more precisely, or when required inputs are unavailable and cannot be obtained.

## Inputs

- model output
- variable definitions and units
- study design
- Any constraints that apply: length, format, deadline, audience, and rules of the institution, platform, or publication involved

## Steps

1. State what the outcome and predictors measure.
2. Interpret coefficients in original units.
3. Read confidence intervals, not just p-values.
4. Check model fit and assumption diagnostics.
5. Avoid causal language unless design supports it.
6. Review the result against the quality checks below and fix gaps before delivering.

## Output

Interpretation note with caveats. State assumptions, sources used, and anything left unverified alongside the deliverable.

## Quality checks

- Units respected
- intervals read
- causality disciplined
- Output matches the requested format and length
- No invented facts, names, numbers, or sources
- Assumptions and unknowns are stated explicitly

## Limits

- Confounding can make coefficients misleading; discuss it.
- Research support only: use lawful, ethical sources, respect privacy, consent, copyright, and institutional approvals, and cite accurately. Findings carry uncertainty; regulated decisions need qualified professional advice.
- If a request conflicts with these limits, explain the boundary briefly and offer the closest legitimate alternative.
