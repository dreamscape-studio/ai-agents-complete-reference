# LM Studio — Downloading models from Hugging Face in the Discover tab (prompt)

[LM Studio overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for LM Studio

LM Studio is free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs. This prompt guide is written for that shape and ties directly to your downloading models from hugging face in the discover tab work: use the documented surface, not a demo. Checked 2026-12-27; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current downloading models from hugging face in the discover tab setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State the goal for downloading models from hugging face in the discover tab in one sentence, with constraints and a deadline.
2. Prepare the inputs only you know; remove secrets and other people's private data.
3. Run a small first pass with LM Studio and read the result critically.
4. Correct course explicitly: name what to keep and what to change.
5. Save the useful output where you will actually find it again.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- Hardware-bound quality and speed: small local models are far weaker than frontier cloud models at tool calling and long-context reasoning
- macOS requires Apple Silicon; Windows needs AVX2 with 16GB+ RAM recommended; Linux ships as AppImage
- Vendor claims are documented claims, not independent tests.

## Copy-ready prompt

```text
Help me with downloading models from hugging face in the discover tab.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
