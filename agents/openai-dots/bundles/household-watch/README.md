# Household watch bundle

[OpenAI dots reference](../../README.md) | [Bundles index](../README.md)

> Unofficial, original bundle for OpenAI dots, checked 2026-12-25. Not affiliated
> with OpenAI. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Bills, price drops, renewals, and housing search with approval before spending.

## Included items

- [bill-increase-watching-recurring-watch](../../skills/bill-increase-watching-recurring-watch/SKILL.md)
- [price-match-watching-draft-and-approve](../../skills/price-match-watching-draft-and-approve/SKILL.md)
- [household-admin-sweep-prompt](../../prompts/household-admin-sweep-prompt.md)

## Setup order

1. Write Custom Rules first: draft freely, ask before sending, spending, deleting, or sharing.
2. Connect only the apps this bundle needs, one at a time, reviewing read versus write permission.
3. Run the smallest included workflow once and review evidence in Activity.
4. Add scheduled watches only after two clean manual runs.
5. Review weekly: Activity, Scheduled, connected apps, and one correction in the affected task.

## Guardrails

- Approval covers one instance, not a standing permission.
- Disconnecting an app stops new sharing but does not erase learned context.
- Verify plan eligibility and limits in your own account; exact quotas are NOT VERIFIED.
