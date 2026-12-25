---
name: alert-rule-design
description: "Use when: Alerts are noisy, missing, or fire after users complain."
license: MIT
---

# Alert Rule Design

## When to use

Alerts are noisy, missing, or fire after users complain.

## Inputs

SLOs; incident history; on-call feedback.

## Steps

1. Alert on user-facing symptoms and burn rate, not raw causes
2. Set thresholds from SLO math, not round numbers
3. Add runbook link and severity to every alert
4. Test alerts with synthetic failures
5. Review fired alerts monthly; delete or tune noisy ones

## Output

Symptom-based alerts with runbooks.

## Quality checks

- Each alert actionable
- synthetic test fired
- noise reviewed on schedule

## Limits

An alert nobody acts on trains people to ignore all alerts.
