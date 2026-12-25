# Refine a Research Question

**Category:** Research

## Purpose

Turn a vague topic into a question research can answer.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn my topic, [TOPIC], into three researchable questions at different scopes (narrow, medium, broad). For each, state what evidence would answer it, where that evidence lives, and what would make the question unanswerable. Recommend one given I have [TIME_AND_RESOURCES].

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
Three scoped questions with evidence needs and a recommendation.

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
| `[TOPIC]` | the subject area |
| `[TIME_AND_RESOURCES]` | time, access, and skills available |

## Expected output

Three scoped questions with evidence needs and a recommendation.

## Tips and variants

- A good question names its population, place, and time period.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
