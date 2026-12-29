# LM Studio — Personalization export (personalization-design)

[LM Studio overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for LM Studio

LM Studio is free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs. This personalization-design guide is written for that shape and ties directly to your chat with documents offline rag workflow work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current chat with documents offline rag workflow setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Export preferences in a readable, portable format.
2. Include inferred items, labelled as inferred.
3. Test re-import into a clean profile.
4. Date the export; stale profiles mislead.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT.

## Evidence of done

- The personalization export artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- Hardware-bound quality and speed: small local models are far weaker than frontier cloud models at tool calling and long-context reasoning
- macOS requires Apple Silicon; Windows needs AVX2 with 16GB+ RAM recommended; Linux ships as AppImage
- Vendor claims are documented claims, not independent tests.
