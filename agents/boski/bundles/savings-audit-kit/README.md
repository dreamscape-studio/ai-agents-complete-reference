# Savings audit kit (Boski bundle)

[Boski overview](../../README.md) | [Bundles index](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Prove every claimed saving: baselines, ledger, realised-versus-claimed audit, double-count prevention and cost netting. This bundle collects original workflows for delegating those errands to Boski, a messaging-first agent documented for money-saving errands and shopping; anything beyond the documented capability set is NOT VERIFIED.

## Skills in this bundle

- [return-label-logistics](../../skills/return-label-logistics/SKILL.md)
- [restocking-fee-challenge](../../skills/restocking-fee-challenge/SKILL.md)
- [partial-refund-negotiation](../../skills/partial-refund-negotiation/SKILL.md)

## Prompts

- [damaged-on-arrival](../../prompts/damaged-on-arrival.md)
- [repair-or-replace](../../prompts/repair-or-replace.md)

## Templates

- [coupon-test-record](../../templates/coupon-test-record.md)
- [checkout-approval-packet](../../templates/checkout-approval-packet.md)

## Companion scripts

- [fee_recovery_estimator.py](../../scripts/fee_recovery_estimator.py) - run with --help
- [break_even_membership.py](../../scripts/break_even_membership.py) - run with --help

## Order of use

1. Fill the template before delegating, recording baselines with sources and dates.
2. Send the prompt with your ceiling and approval gate stated.
3. Follow the skill procedure; stop at every money-moving step for explicit approval.
4. Verify the outcome with the script or against the bank/invoice, then ledger claimed, promised and realised amounts separately.
