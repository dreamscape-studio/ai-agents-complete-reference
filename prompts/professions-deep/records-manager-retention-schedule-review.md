# Records Manager Retention Schedule Review

**Category:** Professions Deep

## Purpose

Review retention periods against legal and business needs.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review schedule [SCHEDULE_SUMMARY] for organisation [ORGANISATION_TYPE]. Flag over-retention, missing categories, legal holds, and destruction approval workflow, with owners per category.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A review with flagged categories and owners.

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
| `[SCHEDULE_SUMMARY]` | schedule summary, with exact names, dates, and numbers where relevant |
| `[ORGANISATION_TYPE]` | organisation type, with exact names, dates, and numbers where relevant |

## Expected output

A review with flagged categories and owners.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
