# LM Studio — Missed schedule recovery (scheduling-and-reminders)

[LM Studio overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for LM Studio

LM Studio is free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs. This scheduling-and-reminders guide is written for that shape and ties directly to your choosing a first gguf model that fits your ram and vram work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current choosing a first gguf model that fits your ram and vram setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Detect a missed firing within one cycle.
2. Replay with context: what was missed and why it matters.
3. Find the failure point: trigger, queue, device or account.
4. Add a heartbeat so silence itself raises an alert.
5. Apply this with LM Studio to your choosing a first gguf model that fits your ram and vram work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT.

## Evidence of done

- The missed schedule recovery artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- Hardware-bound quality and speed: small local models are far weaker than frontier cloud models at tool calling and long-context reasoning
- macOS requires Apple Silicon; Windows needs AVX2 with 16GB+ RAM recommended; Linux ships as AppImage
- Vendor claims are documented claims, not independent tests.
