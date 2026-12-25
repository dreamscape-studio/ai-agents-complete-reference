# Smart shopping kit (Boski bundle)

[Boski overview](../../README.md) | [Bundles index](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Comparison discipline for everyday buys: delivered price, unit price, seller trust, price history and wishlist alerts. This bundle collects original workflows for delegating those errands to Boski, a messaging-first agent documented for money-saving errands and shopping; anything beyond the documented capability set is NOT VERIFIED.

## Skills in this bundle

- [subscription-approval-brief](../../skills/subscription-approval-brief/SKILL.md)
- [bill-line-item-audit](../../skills/bill-line-item-audit/SKILL.md)
- [bill-negotiation-brief](../../skills/bill-negotiation-brief/SKILL.md)

## Prompts

- [compare-delivered-prices](../../prompts/compare-delivered-prices.md)
- [unit-price-check](../../prompts/unit-price-check.md)

## Templates

- [promised-credit-tracker](../../templates/promised-credit-tracker.md)
- [refund-claim-file](../../templates/refund-claim-file.md)

## Companion scripts

- [subscription_annualizer.py](../../scripts/subscription_annualizer.py) - run with --help
- [subscription_overlap_finder.py](../../scripts/subscription_overlap_finder.py) - run with --help

## Order of use

1. Fill the template before delegating, recording baselines with sources and dates.
2. Send the prompt with your ceiling and approval gate stated.
3. Follow the skill procedure; stop at every money-moving step for explicit approval.
4. Verify the outcome with the script or against the bank/invoice, then ledger claimed, promised and realised amounts separately.
