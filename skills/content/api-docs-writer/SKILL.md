---
name: api-docs-writer
description: "Use when an API endpoint or SDK needs reference docs developers can code against."
license: MIT
---

# API Documentation Writer

Original skill written for this reference collection. No external source text is reproduced.

## When to use

Use when an API endpoint or SDK needs reference docs developers can code against. Skip it when a neighboring skill matches the task more precisely, or when required inputs are unavailable and cannot be obtained.

## Inputs

- endpoint specs or code
- auth method
- example requests and responses
- error codes
- Any constraints that apply: length, format, deadline, audience, and rules of the institution, platform, or publication involved

## Steps

1. Document method, path, parameters, and types in a table.
2. Show a working request and response example.
3. List error codes with causes and fixes.
4. State rate limits, pagination, and versioning behavior.
5. Note deprecations with migration guidance.
6. Review the result against the quality checks below and fix gaps before delivering.

## Output

Endpoint reference with examples and error table. State assumptions, sources used, and anything left unverified alongside the deliverable.

## Quality checks

- Examples runnable
- types exact
- errors documented
- Output matches the requested format and length
- No invented facts, names, numbers, or sources
- Assumptions and unknowns are stated explicitly

## Limits

- Examples must use placeholder credentials, never real keys.
- Original writing only. Do not reproduce copyrighted text beyond brief attributed quotation, fabricate evidence or testimonials, or create deceptive content. Verify facts, rights, and platform rules before publishing.
- If a request conflicts with these limits, explain the boundary briefly and offer the closest legitimate alternative.
