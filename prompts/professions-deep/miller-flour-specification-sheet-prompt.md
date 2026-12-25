# Miller Flour Specification Sheet Prompt

**Category:** Professions Deep

## Purpose

Specify flour so bakers get consistent performance.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft a specification for flour milled from wheat [WHEAT_DETAILS] for bakers making [BAKED_GOODS]. Cover protein, moisture, ash, falling number in general terms, extraction rate, storage, and batch traceability fields.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A specification sheet with traceability fields.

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
| `[WHEAT_DETAILS]` | wheat details, with exact names, dates, and numbers where relevant |
| `[BAKED_GOODS]` | baked goods, with exact names, dates, and numbers where relevant |

## Expected output

A specification sheet with traceability fields.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
