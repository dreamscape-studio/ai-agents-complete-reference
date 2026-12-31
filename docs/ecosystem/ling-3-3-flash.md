# Ling-3.3-flash open-weight model (Ant Group inclusionAI) — ecosystem reference

Checked 2026-12-31. Licence/source verification: Hugging Face API model card metadata (license: mit, not gated) at check time.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

A native multimodal mixture-of-experts model at 560B total / 25B active parameters with a 1M-token context window, released under MIT with a companion speculative-decoding drafter and an MIT terminal coding agent (Ling-Harness).

- Category: Models
- Source: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Licence: MIT

## Why it matters for agent builders

- MIT weights with no model-as-a-service revenue cap - unusually permissive at this scale.
- Serving recipes target multi-GPU nodes (for example 8x 141 GB-class GPUs, or 4x Blackwell); FP8 weights are over 500 GB on disk.
- Some published benchmark tasks were revised by the vendor; those scores are not comparable with unmodified runs.

## Limits and honest caveats

The licence is open; the hardware bar is not. This is a data-centre model, not a local one, and launch-week serving needs nightly/pre-release runtimes - re-verify the recipe before planning capacity. Hosted API availability was NOT VERIFIED at check time.

## Attribution

Facts above summarise the official source at https://huggingface.co/inclusionAI/Ling-3.3-flash (MIT).
This page is original text under this repository's MIT licence.
