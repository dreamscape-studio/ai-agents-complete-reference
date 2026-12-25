---
name: error-message-writer
description: "Use when error and empty states must explain what happened and what to do next."
license: MIT
---

# Error Message Writer

Original skill written for this reference collection. No external source text is reproduced.

## When to use

Use when error and empty states must explain what happened and what to do next. Skip it when a neighboring skill matches the task more precisely, or when required inputs are unavailable and cannot be obtained.

## Inputs

- error conditions
- user technical level
- recovery actions available
- tone guidelines
- Any constraints that apply: length, format, deadline, audience, and rules of the institution, platform, or publication involved

## Steps

1. State what happened in plain words, no error codes alone.
2. Say whether user data is safe.
3. Give the next action as a clear button or step.
4. Avoid blaming the user in wording.
5. Cover empty, loading-failed, and permission states too.
6. Review the result against the quality checks below and fix gaps before delivering.

## Output

Error message set mapped to conditions with recovery actions. State assumptions, sources used, and anything left unverified alongside the deliverable.

## Quality checks

- Cause, data safety, and next step in every message
- no blame language
- Output matches the requested format and length
- No invented facts, names, numbers, or sources
- Assumptions and unknowns are stated explicitly

## Limits

- Never expose internal system details, stack traces, or other users data.
- Original writing only. Do not reproduce copyrighted text beyond brief attributed quotation, fabricate evidence or testimonials, or create deceptive content. Verify facts, rights, and platform rules before publishing.
- If a request conflicts with these limits, explain the boundary briefly and offer the closest legitimate alternative.
