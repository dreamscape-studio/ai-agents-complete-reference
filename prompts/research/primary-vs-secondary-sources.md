# Primary vs Secondary Sources

**Category:** Research

## Purpose

Sort sources by closeness to the event or data.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
For research on [TOPIC], classify these materials as primary, secondary, or tertiary and explain borderline cases: [MATERIALS]. Then tell me which claims in my project need primary sources, which can rely on secondary, and where a primary source might mislead despite being firsthand.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A classification with borderline reasoning and usage guidance.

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
| `[TOPIC]` | the research subject |
| `[MATERIALS]` | list of sources or document types |

## Expected output

A classification with borderline reasoning and usage guidance.

## Tips and variants

- Firsthand does not mean accurate; witnesses err with confidence.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
