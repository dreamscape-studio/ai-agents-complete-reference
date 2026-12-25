# Student budget kit (Boski bundle)

[Boski overview](../../README.md) | [Bundles index](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Trials, contracts and fees on a tight budget: trial tracker, student discount checks, contract timing and fee avoidance. This bundle collects original workflows for delegating those errands to Boski, a messaging-first agent documented for money-saving errands and shopping; anything beyond the documented capability set is NOT VERIFIED.

## Skills in this bundle

- [receipt-photo-intake](../../skills/receipt-photo-intake/SKILL.md)
- [damaged-item-claim](../../skills/damaged-item-claim/SKILL.md)
- [wrong-item-recovery](../../skills/wrong-item-recovery/SKILL.md)

## Prompts

- [return-this-item](../../prompts/return-this-item.md)
- [wrong-item-arrived](../../prompts/wrong-item-arrived.md)

## Templates

- [price-watch-card](../../templates/price-watch-card.md)
- [basket-split-worksheet](../../templates/basket-split-worksheet.md)

## Companion scripts

- [bill_increase_analyzer.py](../../scripts/bill_increase_analyzer.py) - run with --help
- [fee_recovery_estimator.py](../../scripts/fee_recovery_estimator.py) - run with --help

## Order of use

1. Fill the template before delegating, recording baselines with sources and dates.
2. Send the prompt with your ceiling and approval gate stated.
3. Follow the skill procedure; stop at every money-moving step for explicit approval.
4. Verify the outcome with the script or against the bank/invoice, then ledger claimed, promised and realised amounts separately.
