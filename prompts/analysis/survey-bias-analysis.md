# Survey Bias Analysis

**Category:** Analysis

## Purpose

Check a survey's design before trusting its results.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse this survey for bias: [SURVEY]. Sponsor and purpose: [SPONSOR]. Check question wording, order effects, response options, sampling and non-response, mode effects, and reporting choices. Estimate direction of bias per issue, state which conclusions remain usable, and rewrite the worst questions fairly.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A bias audit with usable conclusions and rewritten questions.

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
| `[SURVEY]` | questions and method |
| `[SPONSOR]` | who ran it and why |

## Expected output

A bias audit with usable conclusions and rewritten questions.

## Tips and variants

- Who paid and who answered shape results before wording does.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
