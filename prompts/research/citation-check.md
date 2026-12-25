# Citation Check

**Category:** Research

## Purpose

Verify citations support the claims attached to them.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Check these citations against the claims they support: [CLAIMS_AND_CITATIONS]. For each, state whether the source exists as described, whether it actually supports the claim, and whether the citation format matches [STYLE]. Flag anything you cannot verify instead of assuming it is fine.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A per-citation verdict: exists, supports, correctly formatted, or flagged.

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
| `[CLAIMS_AND_CITATIONS]` | claims with their references |
| `[STYLE]` | citation style, for example APA or MLA |

## Expected output

A per-citation verdict: exists, supports, correctly formatted, or flagged.

## Tips and variants

- Never submit a reference you have not personally seen.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
