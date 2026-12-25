# Bill negotiation kit (Boski bundle)

[Boski overview](../../README.md) | [Bundles index](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Invoice to verified saving: line-item audit, competitor verification, negotiation brief, written offer check and two-invoice verification. This bundle collects original workflows for delegating those errands to Boski, a messaging-first agent documented for money-saving errands and shopping; anything beyond the documented capability set is NOT VERIFIED.

## Skills in this bundle

- [app-store-billing-detour](../../skills/app-store-billing-detour/SKILL.md)
- [cancellation-confirmation-capture](../../skills/cancellation-confirmation-capture/SKILL.md)
- [retention-offer-evaluation](../../skills/retention-offer-evaluation/SKILL.md)

## Prompts

- [stop-trial-conversion](../../prompts/stop-trial-conversion.md)
- [negotiate-this-bill](../../prompts/negotiate-this-bill.md)

## Templates

- [trial-tracker](../../templates/trial-tracker.md)
- [bill-negotiation-brief](../../templates/bill-negotiation-brief.md)

## Companion scripts

- [unit_price_comparator.py](../../scripts/unit_price_comparator.py) - run with --help
- [delivered_price_comparator.py](../../scripts/delivered_price_comparator.py) - run with --help

## Order of use

1. Fill the template before delegating, recording baselines with sources and dates.
2. Send the prompt with your ceiling and approval gate stated.
3. Follow the skill procedure; stop at every money-moving step for explicit approval.
4. Verify the outcome with the script or against the bank/invoice, then ledger claimed, promised and realised amounts separately.
