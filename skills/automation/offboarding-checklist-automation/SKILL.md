---
name: offboarding-checklist-automation
description: "Use when revoking access and recovering assets when people leave."
license: MIT
---

# Employee Offboarding Checklist Automation

## When to use

Departures leave accounts and equipment unaccounted for.

## Inputs

- Systems and access list
- Asset register
- Notice periods
- Data handover needs

## Steps

1. Trigger from resignation or termination date immediately
2. Revoke accounts and sessions on the final day, in order of sensitivity
3. Recover equipment against the asset register
4. Transfer files and ownership of documents
5. Confirm completion to HR and IT with a signed checklist

## Output

Offboarding workflow with access revocation proof.

## Quality checks

- All accounts revoked on schedule
- Assets accounted for
- Document ownership transferred

## Limits

- Employment law and contracts govern notice and data handling
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
