# Fact-Check a Claim

**Category:** Research

## Purpose

Test a claim against evidence and rate it honestly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Fact-check this claim: [CLAIM]. It circulates in [CONTEXT]. Break it into testable parts, state what evidence would confirm or refute each part, summarise what reliable sources actually say, and give a rating (true, mostly true, mixed, mostly false, false, or unverifiable) with the reasoning shown.

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A part-by-part check with a reasoned rating and source summary.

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
| `[CLAIM]` | the exact statement |
| `[CONTEXT]` | where you saw it and who it targets |

## Expected output

A part-by-part check with a reasoned rating and source summary.

## Tips and variants

- Quote the claim exactly; paraphrases smuggle in changes.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
