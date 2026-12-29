---
name: deployment-checklist-automation
description: "Use when automating pre-deployment checks: tests, backups, approvals, and rollback readiness."
license: MIT
---

# Deployment Checklist Automation

## When to use

Releases fail from skipped manual steps.

## Inputs

- Release process
- Test suites
- Environments
- Rollback method

## Steps

1. Gate deployment on passing tests and code review
2. Verify backup or snapshot exists before release
3. Require named approval for production changes
4. Automate smoke tests immediately after deploy
5. Keep rollback one command or one click away

## Output

Deployment gates with smoke tests and rollback readiness.

## Quality checks

- No deploy without green tests and approval
- Smoke tests run automatically
- Rollback path tested

## Limits

- Automation supports judgement
- Risky releases still need human calls
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
