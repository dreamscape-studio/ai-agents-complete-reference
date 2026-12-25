# Statistical Claim Check

**Category:** Analysis

## Purpose

Interrogate a statistic before repeating it.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Interrogate this statistical claim: [CLAIM]. Source: [SOURCE]. Ask: who measured what in whom, sample size and selection, base rates, absolute versus relative change, time period chosen, comparison group fairness, and funding. Restate the claim in the most honest form the evidence supports, with uncertainty.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
An interrogation ending in an honest restatement.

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
| `[CLAIM]` | the statistic as stated |
| `[SOURCE]` | where it came from |

## Expected output

An interrogation ending in an honest restatement.

## Tips and variants

- Relative changes without base rates are marketing, not information.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
