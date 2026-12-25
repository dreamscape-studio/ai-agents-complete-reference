# Root Cause Analysis

**Category:** Analysis

## Purpose

Find the cause whose removal prevents recurrence.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Perform root cause analysis on [PROBLEM]. Facts and timeline: [FACTS]. Use a structured method (fishbone categories or causal tree), separate symptoms from causes, test each candidate cause against the timeline, and identify the root cause whose removal prevents recurrence. Propose corrective actions with owners and verification steps.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A causal analysis with corrective actions and verification.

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
| `[PROBLEM]` | the failure or issue |
| `[FACTS]` | what happened and when |

## Expected output

A causal analysis with corrective actions and verification.

## Tips and variants

- If the cause is human error, keep digging; systems shape errors.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
