# Refund recovery kit (Boski bundle)

[Boski overview](../../README.md) | [Bundles index](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Claims, returns and chases: eligibility, evidence, return logistics, status chase and chargeback readiness. This bundle collects original workflows for delegating those errands to Boski, a messaging-first agent documented for money-saving errands and shopping; anything beyond the documented capability set is NOT VERIFIED.

## Skills in this bundle

- [prepaid-plan-exit-math](../../skills/prepaid-plan-exit-math/SKILL.md)
- [duplicate-service-overlap](../../skills/duplicate-service-overlap/SKILL.md)
- [renewal-price-jump-watch](../../skills/renewal-price-jump-watch/SKILL.md)

## Prompts

- [challenge-this-fee](../../prompts/challenge-this-fee.md)
- [chase-promised-credit](../../prompts/chase-promised-credit.md)

## Templates

- [invoice-annotation](../../templates/invoice-annotation.md)
- [fee-chase-log](../../templates/fee-chase-log.md)

## Companion scripts

- [delivered_price_comparator.py](../../scripts/delivered_price_comparator.py) - run with --help
- [subscription_annualizer.py](../../scripts/subscription_annualizer.py) - run with --help

## Order of use

1. Fill the template before delegating, recording baselines with sources and dates.
2. Send the prompt with your ceiling and approval gate stated.
3. Follow the skill procedure; stop at every money-moving step for explicit approval.
4. Verify the outcome with the script or against the bank/invoice, then ledger claimed, promised and realised amounts separately.
