# GPT4All — Opening hours verification (travel-and-local-discovery)

[GPT4All overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for GPT4All

GPT4All is free MIT-licensed desktop app, Python SDK and local inference ecosystem for running open-weight LLMs on consumer hardware. This travel-and-local-discovery guide is written for that shape and ties directly to your cpu threads and inference speed work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current cpu threads and inference speed setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Check hours on the venue's official page, not an aggregator.
2. Confirm holiday and seasonal closures for your exact dates.
3. Verify last-entry and ticket-booking rules, not only closing time.
4. Recheck on the morning of the visit; hours change without notice.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page.

## Evidence of done

- The opening hours verification artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page
- Newer GGUF architectures released after its bundled backend may fail to load, and the curated model catalog can lag current releases
- Quality and speed are bounded by local hardware; larger models need substantial RAM or VRAM and CPU-only generation can be slow
- Vendor claims are documented claims, not independent tests.
