---
name: subscription-renewal-tracking
description: "Use when tracking software and service subscriptions to avoid surprise charges."
license: MIT
---

# Subscription Renewal Tracking

## When to use

Subscriptions renew unnoticed and waste budget.

## Inputs

- Subscription list and costs
- Renewal dates
- Owners and usage
- Cancellation terms

## Steps

1. Inventory every recurring charge from bank and card statements
2. Record renewal date, cost, owner, and actual usage
3. Alert before renewal with a keep-or-cancel prompt
4. Cancel through official channels and confirm in writing
5. Review total subscription spend quarterly

## Output

Subscription register with pre-renewal alerts.

## Quality checks

- No surprise renewals
- Unused subscriptions cancelled
- Quarterly spend total known

## Limits

- Cancelling may end data access
- Export data first
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
