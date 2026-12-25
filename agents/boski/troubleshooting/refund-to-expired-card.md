# Refund sent to an expired card

[Boski overview](../README.md) | [Troubleshooting index](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Symptom

Approved refund never arrives.

## Likely causes

- card replaced since purchase
- merchant sent to original method
- bank holding unmatched credit

## Fix sequence

1. Request payment reference
2. Ask bank to trace
3. Agree reissue route with merchant

## Prevention

Add the cause you actually found to your standing rules or the relevant checklist, and keep the evidence pack for this errand until the money state is confirmed in the bank or on an invoice. If the agent cannot explain what it accessed or changed, pause delegation and revoke the relevant connection first.
