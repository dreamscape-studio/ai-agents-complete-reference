# Marketing A/B Test Plan

**Category:** Marketing

## Purpose

Design a test whose result you can trust and act on.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design an A/B test for [PAGE_OR_CAMPAIGN] to improve [METRIC]. Current baseline: [BASELINE]. Traffic: [TRAFFIC]. State the hypothesis, the single variable, variants, sample size or duration needed, success threshold decided in advance, and what you will do for each outcome (win, lose, inconclusive). Warn about peeking and segment traps.

How to work:
1. Name the single audience and single action this piece must produce.
2. Lead with the customer's outcome, then proof, then the offer.
3. Make every claim checkable; cut superlatives that cannot be supported.

Output format:
A rigorous test plan with pre-committed decision rules.

Quality checks before you finish:
- The message matches the channel and the page or step it sends people to.
- There is one call to action, repeated consistently.
- Success is defined as a measurable number before launch.

Constraints:
- Respect platform rules and advertising law: no misleading claims, fake urgency, or undisclosed sponsorship.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[PAGE_OR_CAMPAIGN]` | what is tested |
| `[METRIC]` | conversion or click rate |
| `[BASELINE]` | current performance |
| `[TRAFFIC]` | visitors or sends per period |

## Expected output

A rigorous test plan with pre-committed decision rules.

## Tips and variants

- Decide the threshold before the test, or you will rationalise after it.
- Variant: ask for three angles (pain, outcome, proof) and test them against each other rather than polishing one guess.
