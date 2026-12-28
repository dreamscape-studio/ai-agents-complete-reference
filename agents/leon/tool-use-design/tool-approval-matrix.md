# Leon — Tool approval matrix (tool-use-design)

[Leon overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Leon

Leon is open-source, self-hosted personal AI assistant with its own agent loop (MIT). This tool-use-design guide is written for that shape and ties directly to your artifact based large output handling work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current artifact based large output handling setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every tool the agent may call and what each can change, spend or send.
2. Grant the narrowest tool that does the job; read-only before write access.
3. Dry-run or preview before any tool call that commits, sends or deletes.
4. Verify tool output against a primary source before acting on it.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change
- New 2.0 documentation is still being written; older guides mostly describe the previous version
- The Windows installer is currently unsigned and may trigger warnings
- Vendor claims are documented claims, not independent tests.
