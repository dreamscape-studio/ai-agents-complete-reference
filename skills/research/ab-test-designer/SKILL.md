---
name: ab-test-designer
description: "Use when a product change needs a valid controlled experiment."
license: MIT
---

# A/B Test Designer

Original skill written for this reference collection. No external source text is reproduced.

## When to use

Use when a product change needs a valid controlled experiment. Skip it when a neighboring skill matches the task more precisely, or when required inputs are unavailable and cannot be obtained.

## Inputs

- change to test
- primary metric
- traffic volume
- runtime constraints
- Any constraints that apply: length, format, deadline, audience, and rules of the institution, platform, or publication involved

## Steps

1. Define hypothesis and one primary metric before launching.
2. Randomize properly, check sample ratio mismatch.
3. Compute required sample and minimum runtime.
4. Pre-commit stopping rules, avoid peeking.
5. Analyze with confidence intervals and segment checks.
6. Review the result against the quality checks below and fix gaps before delivering.

## Output

Experiment plan with metrics and stopping rules. State assumptions, sources used, and anything left unverified alongside the deliverable.

## Quality checks

- Primary metric fixed
- sample computed
- peeking avoided
- Output matches the requested format and length
- No invented facts, names, numbers, or sources
- Assumptions and unknowns are stated explicitly

## Limits

- Do not run tests that harm users or deceive them.
- Research support only: use lawful, ethical sources, respect privacy, consent, copyright, and institutional approvals, and cite accurately. Findings carry uncertainty; regulated decisions need qualified professional advice.
- If a request conflicts with these limits, explain the boundary briefly and offer the closest legitimate alternative.
