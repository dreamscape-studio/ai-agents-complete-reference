# Jan — Digest vs instant (notification-design)

[Jan overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Jan

Jan is open-source local-first desktop AI assistant and model runner (Apache-2.0). This notification-design guide is written for that shape and ties directly to your anthropic provider setup work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current anthropic provider setup setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Instant only when delay costs money or safety.
2. Digest everything else at a fixed time.
3. Make the digest skimmable in under a minute.
4. Measure digest open rate; unread digests get cut.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS.

## Evidence of done

- The digest vs instant artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS
- Offline applies to local-model use; cloud providers, web search/fetch, downloads and external MCP services send data outside the machine
- Principally single-user desktop; no official mobile or multi-user team edition verified
- Vendor claims are documented claims, not independent tests.
