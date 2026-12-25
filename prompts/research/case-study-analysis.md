# Case Study Analysis

**Category:** Research

## Purpose

Extract transferable lessons from a single case.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse this case: [CASE]. Structure: context and constraints, decisions made and alternatives rejected, outcomes with evidence, what was luck versus skill, and three lessons that transfer to [MY_CONTEXT] plus one that does not. Separate facts in the case from your inferences.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A structured case analysis with transferable and non-transferable lessons.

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
| `[CASE]` | the case description or document |
| `[MY_CONTEXT]` | where you want to apply lessons |

## Expected output

A structured case analysis with transferable and non-transferable lessons.

## Tips and variants

- Survivorship bias hides the identical cases that failed; ask about them.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
