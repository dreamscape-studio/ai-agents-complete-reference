# Source Evaluation

**Category:** Research

## Purpose

Judge whether a source deserves your trust.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Evaluate this source for use in [PURPOSE]: [SOURCE_DETAILS]. Assess author expertise, publisher or venue, date and currency, evidence and method, funding or conflicts, and whether independent sources corroborate its key claims. End with a verdict: cite confidently, cite with caution, or do not cite, and why.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A structured credibility assessment with a clear citation verdict.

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
| `[PURPOSE]` | what you will use it for |
| `[SOURCE_DETAILS]` | title, author, venue, date, link or summary |

## Expected output

A structured credibility assessment with a clear citation verdict.

## Tips and variants

- A source can be excellent for one purpose and useless for another; state yours.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
