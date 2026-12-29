# Leon — Artifact-based large-output handling (prompt)

[Leon overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Leon

Leon is open-source, self-hosted personal AI assistant with its own agent loop (MIT). This prompt guide is written for that shape and ties directly to your artifact-based large-output handling work: use the documented surface, not a demo. Checked 2026-12-27; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current artifact-based large-output handling setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State the goal for artifact-based large-output handling in one sentence, with constraints and a deadline.
2. Prepare the inputs only you know; remove secrets and other people's private data.
3. Run a small first pass with Leon and read the result critically.
4. Correct course explicitly: name what to keep and what to change.
5. Save the useful output where you will actually find it again.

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

## Copy-ready prompt

```text
Help me with artifact-based large-output handling.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
