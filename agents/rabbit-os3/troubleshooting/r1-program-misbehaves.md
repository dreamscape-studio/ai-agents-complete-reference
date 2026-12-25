# rabbit OS3 troubleshooting — A created r1 program misbehaves

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## Symptom

A created r1 program misbehaves.

## Fix in order

1. Reproduce with the exact input
2. Check external actions it may have taken
3. Simplify: remove features until the one job works
4. Re-test in r1 studio preview, failure cases first
5. Retire it if it cannot fail gracefully

## Escalate when

Money, messages in your name or file loss are involved: stop, revoke, preserve evidence and use the incident playbook before retrying.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
