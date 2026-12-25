---
name: changelog-writer
description: "Use when a release needs user-facing change notes grouped and prioritized."
license: MIT
---

# Changelog Writer

Original skill written for this reference collection. No external source text is reproduced.

## When to use

Use when a release needs user-facing change notes grouped and prioritized. Skip it when a neighboring skill matches the task more precisely, or when required inputs are unavailable and cannot be obtained.

## Inputs

- commit list or change list
- version and date
- audience (users, developers)
- breaking changes
- Any constraints that apply: length, format, deadline, audience, and rules of the institution, platform, or publication involved

## Steps

1. Group into added, changed, fixed, removed, and breaking.
2. Rewrite internal jargon into user impact.
3. Put breaking changes and migration steps first.
4. Link issues or docs where they help.
5. Keep each entry one line where possible.
6. Review the result against the quality checks below and fix gaps before delivering.

## Output

Changelog entry ready to publish. State assumptions, sources used, and anything left unverified alongside the deliverable.

## Quality checks

- User impact clear
- breaking changes prominent
- grouped consistently
- Output matches the requested format and length
- No invented facts, names, numbers, or sources
- Assumptions and unknowns are stated explicitly

## Limits

- Do not list unreleased or reverted changes as shipped.
- Original writing only. Do not reproduce copyrighted text beyond brief attributed quotation, fabricate evidence or testimonials, or create deceptive content. Verify facts, rights, and platform rules before publishing.
- If a request conflicts with these limits, explain the boundary briefly and offer the closest legitimate alternative.
