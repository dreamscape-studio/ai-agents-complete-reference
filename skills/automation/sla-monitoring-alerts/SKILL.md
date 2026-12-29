---
name: sla-monitoring-alerts
description: "Use when tracking service level targets and alerting before breaches."
license: MIT
---

# SLA Monitoring Alerts

## When to use

Service commitments are breached before anyone notices.

## Inputs

- Services and SLA definitions
- Measurement sources
- Alert thresholds
- Reporting audience

## Steps

1. Define measurement exactly as contracts state
2. Alert at warning thresholds before breach, not after
3. Show remaining time budget per ticket or service
4. Report attainment with breach causes monthly
5. Exclude only contractually excluded downtime

## Output

SLA dashboards with pre-breach warnings.

## Quality checks

- Warnings arrive while recovery is possible
- Measurement matches contract wording
- Breach causes reported

## Limits

- SLA credits and penalties follow contract terms, not dashboards
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
