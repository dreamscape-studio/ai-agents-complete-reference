---
name: log-monitoring-alerts
description: "Use when alerting on error patterns in application and server logs."
license: MIT
---

# Log Monitoring Alerts

## When to use

Errors accumulate unnoticed until users complain.

## Inputs

- Log sources
- Error patterns that matter
- Alert channels
- On-call arrangements

## Steps

1. Define alert-worthy patterns: error spikes, auth failures, disk warnings
2. Set thresholds based on normal baselines
3. Include context in alerts: service, count, sample lines
4. Route by severity to avoid alert fatigue
5. Review alert quality monthly and tune

## Output

Log alerts tuned to baselines with context.

## Quality checks

- Alerts include actionable context
- Noise alerts are tuned or removed
- Severity routing prevents fatigue

## Limits

- Logs may contain personal data
- Handle and retain them carefully
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
