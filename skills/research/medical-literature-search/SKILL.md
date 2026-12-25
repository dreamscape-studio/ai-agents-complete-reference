---
name: medical-literature-search
description: "Use when a health question needs evidence from medical literature, carefully framed."
license: MIT
---

# Medical Literature Search

Original skill written for this reference collection. No external source text is reproduced.

## When to use

Use when a health question needs evidence from medical literature, carefully framed. Skip it when a neighboring skill matches the task more precisely, or when required inputs are unavailable and cannot be obtained.

## Inputs

- health question
- population and intervention
- databases available
- Any constraints that apply: length, format, deadline, audience, and rules of the institution, platform, or publication involved

## Steps

1. Frame the question in PICO format.
2. Search medical databases with controlled vocabulary.
3. Prefer systematic reviews and guidelines over single studies.
4. Appraise study quality and applicability.
5. Summarize evidence with uncertainty, urge clinician discussion.
6. Review the result against the quality checks below and fix gaps before delivering.

## Output

Evidence summary with quality appraisal. State assumptions, sources used, and anything left unverified alongside the deliverable.

## Quality checks

- PICO framed
- hierarchy respected
- uncertainty stated
- Output matches the requested format and length
- No invented facts, names, numbers, or sources
- Assumptions and unknowns are stated explicitly

## Limits

- Information only; personal medical decisions belong with clinicians.
- Research support only: use lawful, ethical sources, respect privacy, consent, copyright, and institutional approvals, and cite accurately. Findings carry uncertainty; regulated decisions need qualified professional advice.
- If a request conflicts with these limits, explain the boundary briefly and offer the closest legitimate alternative.
