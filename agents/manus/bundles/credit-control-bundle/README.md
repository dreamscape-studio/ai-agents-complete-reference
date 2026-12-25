# Bundle: credit control

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## What this bundle is for

Budget planning, burn monitoring, cheaper variants and unit-cost tracking across a billing cycle. A bundle exists because these pieces fail
separately: a strong brief without review discipline wastes credits politely,
and strong review without a credit ceiling arrives after the money is spent.
Used together they produce predictable credit use.

## Components

- [Skill: credit-budget-planning](../../skills/credit-budget-planning/SKILL.md)
- [Skill: cost-per-deliverable-tracking](../../skills/cost-per-deliverable-tracking/SKILL.md)
- [Skill: concurrency-planning](../../skills/concurrency-planning/SKILL.md)
- [Prompt: credit-ceiling-first](../../prompts/credit-ceiling-first.md)
- [Prompt: weekly-credit-ledger](../../prompts/weekly-credit-ledger.md)
- [Script: credit_estimator.py](../../scripts/credit_estimator.py)
- [Script: burn_rate.py](../../scripts/burn_rate.py)
- [Script: credit_ledger.py](../../scripts/credit_ledger.py)

## Running order

1. Start with the first skill to frame scope, ceiling and checkpoints.
2. Send the prompt, adapted with your figures and exclusions.
3. Use the script(s) to measure - estimate before, audit after.
4. Close with the review check below and log credits against the artefact.

## Check

Reserve and abandoned-run accounting included.

## Related

- [Manus overview](../../README.md)
- [All bundles](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
