# Market Sizing

**Category:** Analysis

## Purpose

Size a market bottom-up and top-down, honestly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Size the market for [OFFER] in [REGION]. Approach both ways: top-down from population or industry figures with sources to verify, and bottom-up from reachable customers times realistic spend. Define TAM, SAM, and SOM with explicit assumptions per layer, sanity-check against competitor revenues if known, and give a range, not false precision.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A ranged market size with assumptions exposed per layer.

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
| `[OFFER]` | product or service |
| `[REGION]` | geography |

## Expected output

A ranged market size with assumptions exposed per layer.

## Tips and variants

- Bottom-up numbers survive investor questions; top-down alone does not.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
