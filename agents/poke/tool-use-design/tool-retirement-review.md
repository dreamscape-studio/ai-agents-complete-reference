# Poke — Tool retirement review (tool-use-design)

[Poke overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Poke

Poke is hosted messaging-native personal assistant; no separate app required for the core experience. This tool-use-design guide is written for that shape and ties directly to your link and evidence verification work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current link and evidence verification setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every tool the agent may call and what each can change, spend or send.
2. Grant the narrowest tool that does the job; read-only before write access.
3. Dry-run or preview before any tool call that commits, sends or deletes.
4. Verify tool output against a primary source before acting on it.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: free/Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter/slower mode.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Free/Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter/slower mode
- Proactive/background automation value is mainly on paid plans
- Ultra is expensive and human-task expenses/top-ups can add cost
- Vendor claims are documented claims, not independent tests.
