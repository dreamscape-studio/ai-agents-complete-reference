# Technology Scan

**Category:** Research

## Purpose

Assess a technology's maturity before betting on it.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Assess [TECHNOLOGY] for use in [USE_CASE]. Cover: what it actually does today versus marketing claims, maturity and adoption evidence, leading providers or open-source options with licences, costs at my scale [SCALE], risks and lock-in, and a small pilot that would prove or kill it in [PILOT_PERIOD].

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
An honest maturity assessment with a decisive pilot design.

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
| `[TECHNOLOGY]` | the tool or approach |
| `[USE_CASE]` | what you would use it for |
| `[SCALE]` | users, data, or budget |
| `[PILOT_PERIOD]` | time available to test |

## Expected output

An honest maturity assessment with a decisive pilot design.

## Tips and variants

- A pilot with pre-agreed kill criteria saves more money than any review.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
