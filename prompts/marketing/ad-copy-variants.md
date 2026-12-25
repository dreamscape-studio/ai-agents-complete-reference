# Ad Copy Variants

**Category:** Marketing

## Purpose

Generate ad variants that test different angles, not synonyms.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write [COUNT] ad variants for [OFFER] on [PLATFORM] targeting [AUDIENCE]. Each variant tests a different angle: pain, outcome, proof, curiosity, or offer. Respect character limits for the platform, include headline, primary text, and call to action, and label the hypothesis each variant tests.

How to work:
1. Name the single audience and single action this piece must produce.
2. Lead with the customer's outcome, then proof, then the offer.
3. Make every claim checkable; cut superlatives that cannot be supported.

Output format:
Labelled variants, each testing a distinct angle with its hypothesis.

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
| `[COUNT]` | number of variants |
| `[OFFER]` | what is advertised |
| `[PLATFORM]` | where ads run |
| `[AUDIENCE]` | who sees them |

## Expected output

Labelled variants, each testing a distinct angle with its hypothesis.

## Tips and variants

- Change one element per test or you learn nothing from the result.
- Variant: ask for three angles (pain, outcome, proof) and test them against each other rather than polishing one guess.
