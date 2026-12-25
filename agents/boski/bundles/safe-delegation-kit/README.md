# Safe delegation kit (Boski bundle)

[Boski overview](../../README.md) | [Bundles index](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Approval gates and exit readiness: standing rules, connected-accounts register, evidence packs, incident notes and exit inventory. This bundle collects original workflows for delegating those errands to Boski, a messaging-first agent documented for money-saving errands and shopping; anything beyond the documented capability set is NOT VERIFIED.

## Skills in this bundle

- [repair-versus-replace](../../skills/repair-versus-replace/SKILL.md)
- [refund-status-chase](../../skills/refund-status-chase/SKILL.md)
- [chargeback-readiness](../../skills/chargeback-readiness/SKILL.md)

## Prompts

- [chase-my-refund](../../prompts/chase-my-refund.md)
- [price-match-request](../../prompts/price-match-request.md)

## Templates

- [order-tracking-log](../../templates/order-tracking-log.md)
- [delivery-problem-file](../../templates/delivery-problem-file.md)

## Companion scripts

- [break_even_membership.py](../../scripts/break_even_membership.py) - run with --help
- [warranty_window_checker.py](../../scripts/warranty_window_checker.py) - run with --help

## Order of use

1. Fill the template before delegating, recording baselines with sources and dates.
2. Send the prompt with your ceiling and approval gate stated.
3. Follow the skill procedure; stop at every money-moving step for explicit approval.
4. Verify the outcome with the script or against the bank/invoice, then ledger claimed, promised and realised amounts separately.
