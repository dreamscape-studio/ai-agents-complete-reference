---
name: onboarding-checklist-automation
description: "Use when automating new-hire tasks across IT, HR, and managers."
license: MIT
---

# Employee Onboarding Checklist Automation

## When to use

New starters wait for accounts, equipment, or access.

## Inputs

- Roles and required access
- Equipment list
- Buddy and manager tasks
- Start dates

## Steps

1. Trigger the checklist from the signed offer or start date
2. Create accounts and order equipment with lead time
3. Schedule first-week meetings and training automatically
4. Track completion per owner with reminders
5. Survey new hires at day thirty and fix gaps

## Output

Onboarding workflow with owners and completion tracking.

## Quality checks

- Accounts ready on day one
- Every task has an owner
- Day-thirty feedback reviewed

## Limits

- Access provisioning must follow least-privilege principles
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
