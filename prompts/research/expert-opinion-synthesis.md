# Expert Opinion Synthesis

**Category:** Research

## Purpose

Synthesise expert views without flattening disagreement.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Synthesise expert opinion on [QUESTION]. Summarise the mainstream position and its evidence, the strongest dissenting positions and theirs, where experts agree despite disagreeing elsewhere, and what new evidence would settle the matter. Attribute positions to types of experts, and flag where opinion outruns data. The decision riding on this is [DECISION_AT_STAKE].

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A synthesis preserving disagreement, consensus, and open evidence needs.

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
| `[QUESTION]` | the contested question |
| `[DECISION_AT_STAKE]` | what you must decide |

## Expected output

A synthesis preserving disagreement, consensus, and open evidence needs.

## Tips and variants

- Consensus about facts can coexist with disagreement about policy; keep them separate.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
