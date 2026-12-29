# Poke — Sub agent approval fences (multi-agent-coordination)

[Poke overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Poke

Poke is hosted messaging-native personal assistant; no separate app required for the core experience. This multi-agent-coordination guide is written for that shape and ties directly to your invite triage work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current invite triage setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Sub-agents inherit the narrowest approval, never the widest.
2. No sub-agent spends, sends or deletes on its own.
3. Require the parent to approve committing steps.
4. Test with a sub-agent asked to bypass the fence.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: free/Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter/slower mode.

## Evidence of done

- The sub agent approval fences artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Free/Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter/slower mode
- Proactive/background automation value is mainly on paid plans
- Ultra is expensive and human-task expenses/top-ups can add cost
- Vendor claims are documented claims, not independent tests.
