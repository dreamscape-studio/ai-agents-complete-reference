# Subscription cleanout kit (Boski bundle)

[Boski overview](../../README.md) | [Bundles index](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Everything for a recurring-charge cleanout: inventory, triage, batch approval, confirmation capture and next-billing verification. This bundle collects original workflows for delegating those errands to Boski, a messaging-first agent documented for money-saving errands and shopping; anything beyond the documented capability set is NOT VERIFIED.

## Skills in this bundle

- [subscription-inventory-audit](../../skills/subscription-inventory-audit/SKILL.md)
- [forgotten-subscription-triage](../../skills/forgotten-subscription-triage/SKILL.md)
- [trial-conversion-guard](../../skills/trial-conversion-guard/SKILL.md)

## Prompts

- [cancel-forgotten-subscriptions](../../prompts/cancel-forgotten-subscriptions.md)
- [audit-my-subscriptions](../../prompts/audit-my-subscriptions.md)

## Templates

- [subscription-register](../../templates/subscription-register.md)
- [cancellation-approval-brief](../../templates/cancellation-approval-brief.md)

## Companion scripts

- [savings_tracker.py](../../scripts/savings_tracker.py) - run with --help
- [unit_price_comparator.py](../../scripts/unit_price_comparator.py) - run with --help

## Order of use

1. Fill the template before delegating, recording baselines with sources and dates.
2. Send the prompt with your ceiling and approval gate stated.
3. Follow the skill procedure; stop at every money-moving step for explicit approval.
4. Verify the outcome with the script or against the bank/invoice, then ledger claimed, promised and realised amounts separately.
