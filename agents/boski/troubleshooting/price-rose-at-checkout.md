# Price rose at checkout

[Boski overview](../README.md) | [Troubleshooting index](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Symptom

Basket total exceeds the compared price.

## Likely causes

- shipping added late
- coupon excluded main item
- variant changed price
- taxes by address

## Fix sequence

1. Rebuild delivered total
2. Re-verify coupon
3. Compare again before approving

## Prevention

Add the cause you actually found to your standing rules or the relevant checklist, and keep the evidence pack for this errand until the money state is confirmed in the bank or on an invoice. If the agent cannot explain what it accessed or changed, pause delegation and revoke the relevant connection first.
