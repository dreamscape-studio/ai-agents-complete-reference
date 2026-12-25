# Evidence Table

**Category:** Research

## Purpose

Lay out evidence so strength and gaps are visible.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build an evidence table for the claim [CLAIM]. Columns: source, type of evidence, sample or scope, finding, strength rating with reason, and limitations. Include evidence against the claim. End with a one-paragraph synthesis stating how confident a reasonable person should be and why. Write the synthesis for [AUDIENCE].

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A balanced evidence table with strength ratings and a confidence synthesis.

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
| `[CLAIM]` | the statement under examination |
| `[AUDIENCE]` | who will rely on the conclusion |

## Expected output

A balanced evidence table with strength ratings and a confidence synthesis.

## Tips and variants

- Weight by quality, not by counting sources on each side.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
