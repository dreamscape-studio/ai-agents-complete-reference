# Muse Glimmer 1.5 open-weight model (Meta) — ecosystem reference

Checked 2026-12-26. Licence/source verification: Hugging Face API model card metadata (license: apache-2.0, not gated) at check time.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

Meta's roughly 30B-parameter dense multimodal open-weight model for local agentic and coding work: text, image and video input, text output, very long context, and 4-bit builds aimed at a single 24-32 GB consumer GPU or compatible Mac.

- Category: Models
- Source: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licence: Apache-2.0

## Why it matters for agent builders

- Apache-2.0 weights including the vision encoder and speculative-decoding drafter; a separate usage policy also applies - read both.
- Local inference server (muse-inference) plus support in mainstream local engines; no first-party hosted API, so cost is your hardware.
- Benchmark figures are the vendor's unless an independent evaluator is named; treat them as claims, not measurements.

## Limits and honest caveats

Open weights mean safeguards can be weakened by fine-tuning; modified models need their own evaluation. A 30B model still needs real memory headroom for long context - check the model card's memory table before downloading tens of gigabytes.

## Attribution

Facts above summarise the official source at https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (Apache-2.0).
This page is original text under this repository's MIT licence.
