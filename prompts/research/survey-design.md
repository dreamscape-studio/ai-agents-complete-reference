# Survey Design

**Category:** Research

## Purpose

Write survey questions people can answer honestly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a survey to learn [GOAL] from [RESPONDENTS]. Write at most [QUESTION_COUNT] questions, mixing closed and open formats. Avoid leading, double-barrelled, and loaded wording; include response scales with labelled endpoints; and note how you will check for biased or careless answers. Pilot-test wording on me first if anything is ambiguous.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A ready survey with scales, bias guards, and quality checks.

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
| `[GOAL]` | the decision the survey informs |
| `[RESPONDENTS]` | who will answer |
| `[QUESTION_COUNT]` | maximum length |

## Expected output

A ready survey with scales, bias guards, and quality checks.

## Tips and variants

- Every question should map to a decision; delete the rest.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
