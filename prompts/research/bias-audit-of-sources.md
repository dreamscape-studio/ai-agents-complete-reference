# Bias Audit of Sources

**Category:** Research

## Purpose

Check a source set for one-sidedness before you rely on it.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Audit this set of sources on [TOPIC] for bias: [SOURCES]. Check viewpoint diversity, funding and affiliations, geography and language coverage, date range, and whose voices are missing. Suggest specific types of sources to add to balance the set, and state which conclusions are unsafe until you do.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A bias audit with missing perspectives and unsafe conclusions named.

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
| `[TOPIC]` | the subject |
| `[SOURCES]` | your current source list |

## Expected output

A bias audit with missing perspectives and unsafe conclusions named.

## Tips and variants

- Missing voices are usually the finding, not a footnote.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
