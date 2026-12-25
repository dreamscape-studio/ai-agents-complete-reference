---
name: reproducibility-checklist
description: "Use when computational or experimental work needs documenting for replication."
license: MIT
---

# Reproducibility Checklist

Original skill written for this reference collection. No external source text is reproduced.

## When to use

Use when computational or experimental work needs documenting for replication. Skip it when a neighboring skill matches the task more precisely, or when required inputs are unavailable and cannot be obtained.

## Inputs

- project type
- code and data locations
- environment details
- Any constraints that apply: length, format, deadline, audience, and rules of the institution, platform, or publication involved

## Steps

1. Record software versions and environment exactly.
2. Script analysis end-to-end, no manual steps.
3. Seed random generators and log parameters.
4. Document data provenance and transformations.
5. Test rerunning from clean state.
6. Review the result against the quality checks below and fix gaps before delivering.

## Output

Reproducibility checklist with environment record. State assumptions, sources used, and anything left unverified alongside the deliverable.

## Quality checks

- End-to-end scripted
- versions recorded
- clean rerun tested
- Output matches the requested format and length
- No invented facts, names, numbers, or sources
- Assumptions and unknowns are stated explicitly

## Limits

- Reproducible does not automatically mean correct.
- Research support only: use lawful, ethical sources, respect privacy, consent, copyright, and institutional approvals, and cite accurately. Findings carry uncertainty; regulated decisions need qualified professional advice.
- If a request conflicts with these limits, explain the boundary briefly and offer the closest legitimate alternative.
