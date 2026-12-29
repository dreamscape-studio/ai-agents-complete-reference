---
name: support-ticket-triage
description: "Use when classifying and prioritising support tickets automatically with human oversight."
license: MIT
---

# Support Ticket Triage Automation

## When to use

Ticket volume overwhelms manual sorting.

## Inputs

- Ticket channels
- Categories and priorities
- Team skills
- Service level targets

## Steps

1. Classify by keywords and sender type into categories
2. Set priority by impact signals: outage, payment, account access
3. Auto-assign by category with load balancing
4. Send acknowledgement with ticket number and expected response
5. Review misclassifications weekly and retrain rules

## Output

Triage rules with acknowledgements and weekly review.

## Quality checks

- Urgent tickets surface immediately
- Acknowledgements set honest expectations
- Misclassifications reviewed and fixed

## Limits

- Automation must never close tickets without human review
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
