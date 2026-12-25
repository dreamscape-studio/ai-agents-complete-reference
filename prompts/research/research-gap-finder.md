# Research Gap Finder

**Category:** Research

## Purpose

Find the gap a new study could genuinely fill.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Given this summary of what is known about [TOPIC]: [KNOWN], identify five research gaps. For each: what is missing, why it matters, who would care, a feasible study design, and whether the gap is real or merely unsearched. Rank by value divided by effort for a [RESEARCHER_LEVEL] researcher.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
Five ranked gaps with feasible designs and reality checks.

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
| `[TOPIC]` | the field |
| `[KNOWN]` | summary of existing knowledge |
| `[RESEARCHER_LEVEL]` | student, professional, or independent |

## Expected output

Five ranked gaps with feasible designs and reality checks.

## Tips and variants

- Check recent preprints and theses before claiming a gap is empty.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
