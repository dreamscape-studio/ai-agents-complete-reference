# Quality Inspector Incoming Goods Sampling Plan

**Category:** Professions Deep

## Purpose

Sample incoming goods proportionate to risk.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a sampling plan for component [COMPONENT] from supplier [SUPPLIER_HISTORY]. Cover sample size reasoning in general terms, defect classes, measurement tools, and quarantine and concession routes.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A sampling plan with defect classes.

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
| `[COMPONENT]` | component, with exact names, dates, and numbers where relevant |
| `[SUPPLIER_HISTORY]` | supplier history, with exact names, dates, and numbers where relevant |

## Expected output

A sampling plan with defect classes.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
