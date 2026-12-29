---
name: contract-renewal-reminders
description: "Use when tracking contract end dates and notice periods so renewals are deliberate."
license: MIT
---

# Contract Renewal Reminders

## When to use

Contracts auto-renew or lapse by surprise.

## Inputs

- Contract list with end dates
- Notice periods
- Owners
- Renewal decision process

## Steps

1. Record end date, notice deadline, and owner per contract
2. Remind at notice deadline minus decision time
3. Attach the contract and usage summary to reminders
4. Track decision: renew, renegotiate, or exit
5. Report upcoming renewals quarterly

## Output

Renewal calendar with decision tracking.

## Quality checks

- Reminders arrive before notice deadlines
- Every contract has an owner
- Decisions recorded, not assumed

## Limits

- Reminder systems do not replace reading contract terms
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
