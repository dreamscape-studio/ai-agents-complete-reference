# Auditor Evidence Request List

**Category:** Professions

## Purpose

Ask for exactly the evidence an audit needs, once.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft an evidence request list for auditing [AREA] at [ORGANISATION_TYPE] for [PERIOD]. Group requests by assertion or risk, specify format and sample approach, and add a short note explaining why each item is needed so the client can respond first time.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A grouped evidence request list with format, period, and reason for each item.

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
| `[AREA]` | area, with exact names, dates, and numbers where relevant |
| `[ORGANISATION_TYPE]` | organisation type, with exact names, dates, and numbers where relevant |
| `[PERIOD]` | the time period covered |

## Expected output

A grouped evidence request list with format, period, and reason for each item.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
