# Big purchase kit (Boski bundle)

[Boski overview](../../README.md) | [Bundles index](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Expensive items bought carefully: spec matching, landed cost, approval packet, order tracking and protection deadlines. This bundle collects original workflows for delegating those errands to Boski, a messaging-first agent documented for money-saving errands and shopping; anything beyond the documented capability set is NOT VERIFIED.

## Skills in this bundle

- [competitor-quote-verification](../../skills/competitor-quote-verification/SKILL.md)
- [fee-waiver-chase](../../skills/fee-waiver-chase/SKILL.md)
- [bill-credit-tracking](../../skills/bill-credit-tracking/SKILL.md)

## Prompts

- [is-this-sale-real](../../prompts/is-this-sale-real.md)
- [watch-this-price](../../prompts/watch-this-price.md)

## Templates

- [return-shipment-record](../../templates/return-shipment-record.md)
- [damaged-item-report](../../templates/damaged-item-report.md)

## Companion scripts

- [subscription_overlap_finder.py](../../scripts/subscription_overlap_finder.py) - run with --help
- [refund_deadline_calculator.py](../../scripts/refund_deadline_calculator.py) - run with --help

## Order of use

1. Fill the template before delegating, recording baselines with sources and dates.
2. Send the prompt with your ceiling and approval gate stated.
3. Follow the skill procedure; stop at every money-moving step for explicit approval.
4. Verify the outcome with the script or against the bank/invoice, then ledger claimed, promised and realised amounts separately.
