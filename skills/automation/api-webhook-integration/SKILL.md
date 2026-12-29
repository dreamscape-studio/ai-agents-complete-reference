---
name: api-webhook-integration
description: "Use when connecting systems so events in one trigger actions in another."
license: MIT
---

# API Webhook Integration

## When to use

Manual copying between tools wastes time and causes errors.

## Inputs

- Systems involved and their APIs
- Events and actions
- Authentication method
- Failure handling needs

## Steps

1. Map events to actions with exact payload fields
2. Authenticate with keys stored in a secrets manager
3. Verify webhook signatures where supported
4. Make handlers idempotent against duplicate deliveries
5. Log deliveries and alert on repeated failures

## Output

A webhook integration with signature checks and failure alerts.

## Quality checks

- Duplicate deliveries cause no duplicate actions
- Signatures verified
- Failures alert a human

## Limits

- Never hard-code API keys in code or documents
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
