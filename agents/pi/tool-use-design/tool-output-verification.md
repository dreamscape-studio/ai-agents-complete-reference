# Pi — Tool output verification (tool-use-design)

[Pi overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Pi

Pi is hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk. This tool-use-design guide is written for that shape and ties directly to your vocabulary building work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current vocabulary building setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every tool the agent may call and what each can change, spend or send.
2. Grant the narrowest tool that does the job; read-only before write access.
3. Dry-run or preview before any tool call that commits, sends or deletes.
4. Verify tool output against a primary source before acting on it.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: no documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work
- No image generation, upload or editing documented in sources checked
- Usage caps and cooldowns for heavy use, with no paid tier to raise them; exact cap NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
