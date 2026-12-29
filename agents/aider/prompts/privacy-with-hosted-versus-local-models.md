# Aider — Privacy With Hosted Versus Local Models (prompt)

[Aider overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Aider

Aider is open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM. This prompt guide is written for that shape and ties directly to your privacy with hosted versus local models work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current privacy with hosted versus local models setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State the goal for privacy with hosted versus local models in one sentence, with constraints and a deadline.
2. Prepare the inputs only you know; remove secrets and other people's private data.
3. Run a small first pass with Aider and read the result critically.
4. Correct course explicitly: name what to keep and what to change.
5. Save the useful output where you will actually find it again.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: a capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings
- Hosted-model token costs vary with repository context, added files, chat history, and model choice, so monthly spend is not fixed
- Edit quality depends heavily on the selected model and can produce incorrect or incomplete changes that require review and testing
- Vendor claims are documented claims, not independent tests.

## Copy-ready prompt

```text
Help me with privacy with hosted versus local models.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
