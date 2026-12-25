# Risk Analysis

**Category:** Analysis

## Purpose

Analyse risks by likelihood, impact, and detectability.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse risks for [PROJECT_OR_DECISION]. Context: [CONTEXT]. For each major risk: cause, likelihood with reasoning, impact in concrete terms, how early it can be detected, mitigation, contingency, and residual risk after mitigation. Rank by expected damage and flag risks that are correlated, so one event triggers several.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A ranked risk analysis with detection and residual risk.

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
| `[PROJECT_OR_DECISION]` | subject |
| `[CONTEXT]` | constraints and environment |

## Expected output

A ranked risk analysis with detection and residual risk.

## Tips and variants

- Correlated risks are the ones that sink plans; hunt for them.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
