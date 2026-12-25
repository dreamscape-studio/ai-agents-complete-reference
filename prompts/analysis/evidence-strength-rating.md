# Evidence Strength Rating

**Category:** Analysis

## Purpose

Rate how strong evidence is for a claim.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Rate the evidence for [CLAIM] given these sources: [SOURCES]. Apply criteria: study design, sample, replication, consistency, effect size, conflicts of interest, and directness to my context [CONTEXT]. Give an overall strength rating with justification, what would raise or lower it, and how to phrase the claim responsibly at this strength.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A justified strength rating with responsible phrasing.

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
| `[CLAIM]` | the statement |
| `[SOURCES]` | evidence available |
| `[CONTEXT]` | where you will apply it |

## Expected output

A justified strength rating with responsible phrasing.

## Tips and variants

- Responsible phrasing at current strength prevents overclaiming.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
