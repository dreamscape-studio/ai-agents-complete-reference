# Pre-Mortem

**Category:** Analysis

## Purpose

Imagine failure in advance to prevent it.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Run a pre-mortem on [PLAN] launching [WHEN]. Assume it failed badly by [FUTURE_DATE]. Generate failure stories across product, market, execution, team, and external causes; rank by likelihood and damage; convert top risks into preventive actions, early warning indicators, and kill criteria. End with changes to make to the plan this week.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
Failure stories converted into prevention and kill criteria.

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
| `[PLAN]` | the initiative |
| `[WHEN]` | launch timing |
| `[FUTURE_DATE]` | imagined failure point |

## Expected output

Failure stories converted into prevention and kill criteria.

## Tips and variants

- Pre-mortems license honesty that optimism usually suppresses.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
