# Feasibility Study

**Category:** Analysis

## Purpose

Test whether an idea can work before committing.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Assess feasibility of [IDEA] in [CONTEXT]. Dimensions: technical, market, financial, operational, legal or regulatory, and timeline. For each: evidence, biggest unknown, cheapest test to resolve it, and a traffic-light verdict. End with overall recommendation: proceed, pilot, pivot, or stop, with the deciding factor named.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A dimension-by-dimension feasibility verdict with cheap tests.

Quality checks before you finish:
- Evidence quality is weighed, not merely counted.
- Absolute and relative figures are not confused.
- The recommendation states its own fragility and next evidence to gather.

Constraints:
- Distinguish correlation from causation and flag where data cannot settle the question.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[IDEA]` | the proposal |
| `[CONTEXT]` | resources and environment |

## Expected output

A dimension-by-dimension feasibility verdict with cheap tests.

## Tips and variants

- The cheapest test of the biggest unknown is the next step, always.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
