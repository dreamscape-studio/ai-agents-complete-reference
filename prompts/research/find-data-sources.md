# Find Data Sources

**Category:** Research

## Purpose

Locate datasets that fit your question and licence needs.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I need data on [SUBJECT] covering [COVERAGE] to answer [QUESTION]. Suggest specific public datasets and sources, what each contains, update frequency, access method, licence or terms, and known quality issues. Rank them by fit and warn me about any that look right but measure something else.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A ranked source list with contents, access, licence, and quality notes.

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
| `[SUBJECT]` | the phenomenon to measure |
| `[COVERAGE]` | places and years needed |
| `[QUESTION]` | what the data must answer |

## Expected output

A ranked source list with contents, access, licence, and quality notes.

## Tips and variants

- Check the licence before building anything on a dataset.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
