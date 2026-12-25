# Tailor Resume to a Job Posting

**Category:** Career

## Purpose

Match a resume to a posting without fabricating experience.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Tailor my resume to this job posting. Posting: [POSTING]. My resume: [RESUME]. Identify the posting's must-have requirements, map my real experience to each, rewrite summary and bullets using the posting's language where truthful, list gaps honestly with how to address them, and note keywords for applicant tracking systems. Never invent experience.

How to work:
1. Lead with evidence: achievements, numbers, and specific examples.
2. Tailor to the reader's needs while staying completely truthful.
3. End with a clear, small next step for the reader.

Output format:
A tailored resume draft with requirement mapping and honest gaps.

Quality checks before you finish:
- Nothing is claimed that cannot be defended in conversation.
- The reader's criteria are addressed in their own language where honest.
- Length and format suit how busy readers actually scan.

Constraints:
- Never invent experience, credentials, metrics, or references.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[POSTING]` | the job advertisement |
| `[RESUME]` | your current resume |

## Expected output

A tailored resume draft with requirement mapping and honest gaps.

## Tips and variants

- Mirror their vocabulary for skills you genuinely have; systems and humans both notice.
- Variant: ask for a concise version (half the length) for portals, messages, or time-pressed readers.
