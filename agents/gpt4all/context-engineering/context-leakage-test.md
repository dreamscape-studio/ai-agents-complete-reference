# GPT4All — Context leakage test (context-engineering)

[GPT4All overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for GPT4All

GPT4All is free MIT-licensed desktop app, Python SDK and local inference ecosystem for running open-weight LLMs on consumer hardware. This context-engineering guide is written for that shape and ties directly to your frozen maintenance risk assessment work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current frozen maintenance risk assessment setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Plant a private marker fact in one user's context.
2. Ask from another user, session and channel for that marker.
3. Try indirect asks: summaries, translations, completions.
4. Fix any leak at the boundary, then re-run the whole test.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page.

## Evidence of done

- The context leakage test artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page
- Newer GGUF architectures released after its bundled backend may fail to load, and the curated model catalog can lag current releases
- Quality and speed are bounded by local hardware; larger models need substantial RAM or VRAM and CPU-only generation can be slow
- Vendor claims are documented claims, not independent tests.
