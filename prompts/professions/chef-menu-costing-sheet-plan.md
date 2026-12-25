# Chef Menu Costing Sheet Plan

**Category:** Professions

## Purpose

Cost a dish properly, including waste and labour reality.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan a costing sheet for [DISH] serving [PORTIONS], using ingredient costs I provide [INGREDIENT_COSTS]. Include yield and waste allowance, garnish and oil, packaging if takeaway, and target food-cost percentage [TARGET], then show the selling price each margin implies. Show arithmetic.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A costing layout with worked arithmetic and price implications.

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
| `[DISH]` | dish, with exact names, dates, and numbers where relevant |
| `[PORTIONS]` | portions, with exact names, dates, and numbers where relevant |
| `[INGREDIENT_COSTS]` | ingredient costs, with exact names, dates, and numbers where relevant |
| `[TARGET]` | the target value or standard |

## Expected output

A costing layout with worked arithmetic and price implications.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
