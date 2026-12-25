# Hypothesis Generator

**Category:** Research

## Purpose

Generate testable hypotheses, not vague hunches.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Generate five testable hypotheses about [PHENOMENON] in [CONTEXT]. For each: the predicted relationship, how you would measure both sides, what result would falsify it, and one confound to control. Rank them by how much we would learn if they turned out false.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
Five falsifiable hypotheses with measurement and confound notes.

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
| `[PHENOMENON]` | what you observe |
| `[CONTEXT]` | setting and population |

## Expected output

Five falsifiable hypotheses with measurement and confound notes.

## Tips and variants

- A hypothesis that cannot fail cannot teach you anything.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
