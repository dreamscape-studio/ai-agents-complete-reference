---
name: password-rotation-reminders
description: "Use when reminding teams to rotate shared or service credentials on schedule."
license: MIT
---

# Password Rotation Reminders

## When to use

Shared credentials age without review.

## Inputs

- Credential inventory locations (not values)
- Rotation policy
- Owners
- Systems affected

## Steps

1. Inventory where credentials exist without recording their values
2. Schedule rotation reminders by sensitivity
3. Rotate through official admin tools and update vaults
4. Verify dependent services after each rotation
5. Log rotation dates and owners only

## Output

Rotation schedule with verification steps.

## Quality checks

- No credential values in tickets or documents
- Dependent services verified after rotation
- Overdue rotations escalate

## Limits

- Never store or transmit passwords in plain text or chat
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
