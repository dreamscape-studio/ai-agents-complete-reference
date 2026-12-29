---
name: crm-lead-routing
description: "Use when routing new leads to owners by territory, product, or round-robin rules."
license: MIT
---

# CRM Lead Routing

## When to use

Leads wait unassigned or go to the wrong person.

## Inputs

- Lead sources
- Assignment rules
- Team capacity
- Response time targets

## Steps

1. Define routing rules in priority order with a fallback owner
2. Assign instantly and notify the owner with lead context
3. Track first-response time per lead
4. Reassign automatically if untouched past the target
5. Report routing balance and response times weekly

## Output

Lead routing rules with response tracking.

## Quality checks

- No lead sits unassigned
- Fallback owner catches edge cases
- Response times measured

## Limits

- Lead data handling must follow privacy and consent rules
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
