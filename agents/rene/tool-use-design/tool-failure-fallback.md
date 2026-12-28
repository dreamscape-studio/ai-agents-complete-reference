# Rene — Tool failure fallback (tool-use-design)

[Rene overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Rene

Rene is hosted messaging personal agent, currently positioned as a personal health/life-planning agent. This tool-use-design guide is written for that shape and ties directly to your group plan coordination drafts work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current group plan coordination drafts setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every tool the agent may call and what each can change, spend or send.
2. Grant the narrowest tool that does the job; read-only before write access.
3. Dry-run or preview before any tool call that commits, sends or deletes.
4. Verify tool output against a primary source before acting on it.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: paid pricing, free limits, credits and entitlements are not clearly published on the official website.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Paid pricing, free limits, credits and entitlements are not clearly published on the official website
- Terms describe Rene as new/experimental; features may change or be removed
- Outputs can be incomplete or inaccurate; not a substitute for medical, legal, financial, safety or emergency advice
- Vendor claims are documented claims, not independent tests.
