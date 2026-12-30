# Ollama — Format conversion (file-and-document-handling)

[Ollama overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Ollama

Ollama is local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models. This file-and-document-handling guide is written for that shape and ties directly to your claude code with local models work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current claude code with local models setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Convert a copy, never the only original.
2. Check tables, footnotes and images survive conversion.
3. Compare page and word counts before and after.
4. Keep the source until the converted file is verified.
5. Apply this with Ollama to your claude code with local models work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it.

## Evidence of done

- The format conversion artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- Local quality and speed are bounded by the user's RAM, VRAM and CPU/GPU; large models may not fit or may run slowly on consumer hardware
- Model licences vary by model and are separate from Ollama's MIT licence; check each model's terms before commercial use
- Vendor claims are documented claims, not independent tests.
