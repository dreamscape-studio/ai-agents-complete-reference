# Warehouse Supervisor Pick Error Review

**Category:** Professions

## Purpose

Find why picking errors happen without blaming first.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse these pick errors [ERROR_DATA] in [WAREHOUSE_CONTEXT]. Group by likely cause such as location, labelling, similar packaging, or workload peaks, suggest a check for each cause, and propose fixes ordered by effort versus error reduction.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
An error review grouped by cause with checks and ordered fixes.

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
| `[ERROR_DATA]` | error data, with exact names, dates, and numbers where relevant |
| `[WAREHOUSE_CONTEXT]` | warehouse context, with exact names, dates, and numbers where relevant |

## Expected output

An error review grouped by cause with checks and ordered fixes.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
