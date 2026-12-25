# Plumber Quote Scope Clarifier

**Category:** Professions

## Purpose

Make a plumbing quote unambiguous before work starts.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Rewrite this plumbing quote [QUOTE_TEXT] into a clear scope for [JOB]: what is included, what is excluded, parts and who supplies them, access needed, how surprises behind walls or under floors are handled, and how the final price can change.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A clear scope statement with inclusions, exclusions, and variation rules.

Quality checks before you finish:
- Every name, date, and number matches what was provided.
- Fact, judgement, and unknowns are clearly separated.
- The output is usable by the next person without extra explanation.

Constraints:
- Do not invent facts, results, qualifications, or regulations; flag gaps instead.
- Regulated advice (medical, legal, financial, safety) stays general until a qualified professional confirms it for the specific case.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[QUOTE_TEXT]` | quote text, with exact names, dates, and numbers where relevant |
| `[JOB]` | job, with exact names, dates, and numbers where relevant |

## Expected output

A clear scope statement with inclusions, exclusions, and variation rules.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
