---
name: cron-job-audit
description: "Use when auditing cron and scheduled jobs for orphans, failures, and security risks."
license: MIT
---

# Scheduled Job Audit

## When to use

Scheduled jobs accumulate and fail unnoticed.

## Inputs

- Systems with schedulers
- Job owners
- Logs
- Criticality of each job

## Steps

1. Inventory every scheduled job with owner and purpose
2. Check last run status and duration trends
3. Remove or disable orphaned jobs after owner confirmation
4. Review permissions and credentials jobs run with
5. Alert on failures and on jobs that stop running entirely

## Output

A job inventory with owners, status, and cleanup actions.

## Quality checks

- Every job has an owner and purpose
- Failures and silent stops alert
- Orphans removed with confirmation

## Limits

- Disabling jobs can break hidden dependencies
- Confirm with owners first
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
