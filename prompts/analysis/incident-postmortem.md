# Incident Postmortem

**Category:** Analysis

## Purpose

Learn from an incident without blame or amnesia.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a postmortem for incident [INCIDENT]. Timeline: [TIMELINE]. Impact: [IMPACT]. Cover detection, response, root cause, contributing factors, what went well, where luck helped, corrective actions with owners and dates, and how completion will be verified. Blameless tone: examine systems and information available at the time, not hindsight.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A blameless postmortem with verified corrective actions.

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
| `[INCIDENT]` | what failed |
| `[TIMELINE]` | sequence of events |
| `[IMPACT]` | users, revenue, duration |

## Expected output

A blameless postmortem with verified corrective actions.

## Tips and variants

- Actions without owners and dates are wishes recorded in a document.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
