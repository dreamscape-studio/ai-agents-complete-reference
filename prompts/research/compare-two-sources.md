# Compare Two Sources

**Category:** Research

## Purpose

See where sources agree, clash, and talk past each other.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Compare these two sources on [TOPIC]. Source A: [SOURCE_A]. Source B: [SOURCE_B]. Build a table of their claims, evidence, methods, and assumptions; mark agreements, direct contradictions, and differences of definition. Explain the most likely reason for the biggest disagreement.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A claim-by-claim comparison table with the key disagreement explained.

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
| `[TOPIC]` | the shared subject |
| `[SOURCE_A]` | first source summary or text |
| `[SOURCE_B]` | second source summary or text |

## Expected output

A claim-by-claim comparison table with the key disagreement explained.

## Tips and variants

- Check definitions first; many contradictions are vocabulary in disguise.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
