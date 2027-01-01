# PrivateGPT — Bug reproduction brief (coding-and-development)

[PrivateGPT overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for PrivateGPT

PrivateGPT is open-source private AI API layer for local models: document ingestion, retrieval with citations (RAG), tools, MCP connectors and database/CSV access behind a Claude-style messages API — a developer backend, not a general-purpose assistant. This coding-and-development guide is written for that shape and ties directly to your hallucination controls work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current hallucination controls setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State expected versus actual behaviour in one sentence each.
2. Record exact steps, input, environment and version that reproduce the bug.
3. Shrink the case to the smallest example that still fails.
4. Attach logs and error text verbatim; redact secrets before sharing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product.

## Evidence of done

- The bug reproduction brief artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product
- It runs no models itself: you must provision, size and maintain an inference server plus an embedding model, and answer quality is capped by the local models you can afford to run
- No OAuth or organisation management in the open layer (per the project's compatibility table); multi-user governance means building it yourself or buying Zylon
- Vendor claims are documented claims, not independent tests.
