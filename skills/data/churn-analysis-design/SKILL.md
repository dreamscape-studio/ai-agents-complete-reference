---
name: churn-analysis-design
description: "Use when: Churn drivers need analysis separating voluntary, involuntary, dormant."
license: MIT
---

# Churn Analysis Design

## When to use

Churn drivers need analysis separating voluntary, involuntary, dormant.

## Inputs

Subscription/usage data; cancellation reasons; billing failures.

## Steps

1. Define churn event and grace period explicitly
2. Split involuntary (payment) from voluntary churn
3. Compare churned vs retained on pre-churn behavior
4. Check save offers/winback effects separately
5. Validate reason codes against support tickets sample

## Output

Churn breakdown by type with behavioral predictors.

## Quality checks

- Types separated
- pre-churn signals found
- reasons validated

## Limits

Treating payment failures as dissatisfaction misdirects fixes.
