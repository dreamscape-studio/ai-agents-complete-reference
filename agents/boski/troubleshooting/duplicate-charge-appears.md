# Duplicate charge appears

[Boski overview](../README.md) | [Troubleshooting index](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Symptom

Same amount charged twice.

## Likely causes

- retry after failed payment
- two accounts subscribed
- merchant billing error

## Fix sequence

1. Match references and dates
2. Ask merchant first
3. Bank dispute if refused

## Prevention

Add the cause you actually found to your standing rules or the relevant checklist, and keep the evidence pack for this errand until the money state is confirmed in the bank or on an invoice. If the agent cannot explain what it accessed or changed, pause delegation and revoke the relevant connection first.
