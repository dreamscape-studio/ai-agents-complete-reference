# GPT4All — Recurring schedules (scheduling-and-reminders)

[GPT4All overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for GPT4All

GPT4All is free MIT-licensed desktop app, Python SDK and local inference ecosystem for running open-weight LLMs on consumer hardware. This scheduling-and-reminders guide is written for that shape and ties directly to your checking localdocs sources work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current checking localdocs sources setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State recurrence in plain words: every weekday, first Monday, each quarter.
2. Set an end condition or review date at creation.
3. Handle month-end and leap dates explicitly.
4. Audit the series after the first month of firings.
5. Apply this with GPT4All to your checking localdocs sources work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page.

## Evidence of done

- The recurring schedules artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page
- Newer GGUF architectures released after its bundled backend may fail to load, and the curated model catalog can lag current releases
- Quality and speed are bounded by local hardware; larger models need substantial RAM or VRAM and CPU-only generation can be slow
- Vendor claims are documented claims, not independent tests.
