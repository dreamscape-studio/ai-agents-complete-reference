# User Feedback Theme Analysis

**Category:** Analysis

## Purpose

Find patterns in feedback without cherry-picking.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse this user feedback: [FEEDBACK]. Product: [PRODUCT]. Cluster into themes with counts, separate bugs, usability issues, feature requests, and praise, quote representative examples per theme, estimate severity and frequency, and prioritise fixes. Flag vocal-minority risks and segments whose feedback differs.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
Themed feedback with counts, severity, and priorities.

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
| `[FEEDBACK]` | reviews, tickets, survey text |
| `[PRODUCT]` | what users use |

## Expected output

Themed feedback with counts, severity, and priorities.

## Tips and variants

- Count themes before quoting them; loud is not the same as common.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
