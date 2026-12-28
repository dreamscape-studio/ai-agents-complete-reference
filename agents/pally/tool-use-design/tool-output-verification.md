# Pally — Tool output verification (tool-use-design)

[Pally overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Pally

Pally is closed cloud assistant inside existing messaging apps; optional cloud Mac. This tool-use-design guide is written for that shape and ties directly to your follow up automation skill work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current follow up automation skill setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every tool the agent may call and what each can change, spend or send.
2. Grant the narrowest tool that does the job; read-only before write access.
3. Dry-run or preview before any tool call that commits, sends or deletes.
4. Verify tool output against a primary source before acting on it.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: numerical usage limit is unpublished.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Numerical usage limit is unpublished
- Privacy policy states data may train/evaluate Pally models unless you opt out (Google data excluded from generalised training)
- Connecting WhatsApp, iMessage, email, banking and saved logins is extensive exposure
- Vendor claims are documented claims, not independent tests.
