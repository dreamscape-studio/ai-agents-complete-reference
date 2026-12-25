# rabbit OS3 troubleshooting — A message was sent before approval

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## Symptom

A message was sent before approval.

## Fix in order

1. Revoke the channel access first
2. Preserve the sent message and timestamps
3. Contact the recipient yourself with context
4. Write the incident note
5. Tighten to draft-don't-send before reconnecting

## Escalate when

Money, messages in your name or file loss are involved: stop, revoke, preserve evidence and use the incident playbook before retrying.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
