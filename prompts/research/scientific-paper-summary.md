# Scientific Paper Summary

**Category:** Research

## Purpose

Summarise a paper's real contribution and its limits.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Summarise this paper for a [READER_LEVEL] reader: [PAPER]. Cover the question, method in plain language, main results with numbers, what the authors claim, what the data actually supports, limitations, and what study should come next. Do not exaggerate beyond the evidence.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A faithful summary separating claims from supported conclusions.

Quality checks before you finish:
- Claims are proportional to the strength of the evidence behind them.
- Contrary evidence and missing perspectives are included, not hidden.
- Numbers carry their source, date, and population.

Constraints:
- Do not fabricate citations, quotations, or statistics; mark unverifiable items clearly.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[READER_LEVEL]` | for example undergraduate or specialist in another field |
| `[PAPER]` | abstract, text, or full details |

## Expected output

A faithful summary separating claims from supported conclusions.

## Tips and variants

- Sample size and who was studied decide how far results travel.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
