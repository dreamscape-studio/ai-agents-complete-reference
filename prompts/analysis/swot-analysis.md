# SWOT Analysis With Actions

**Category:** Analysis

## Purpose

Turn SWOT from a poster into decisions.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Do a SWOT analysis for [ORGANISATION_OR_PROJECT] in [MARKET]. Evidence I have: [EVIDENCE]. Strengths and weaknesses must be internal and specific; opportunities and threats external with timeframes. Then cross them: how strengths capture opportunities, how weaknesses expose threats, and three strategic moves that follow. Flag generic entries and replace them.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A specific SWOT with crossed strategies and moves.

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
| `[ORGANISATION_OR_PROJECT]` | subject |
| `[MARKET]` | context |
| `[EVIDENCE]` | known facts |

## Expected output

A specific SWOT with crossed strategies and moves.

## Tips and variants

- A SWOT without resulting moves is wall decoration.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
