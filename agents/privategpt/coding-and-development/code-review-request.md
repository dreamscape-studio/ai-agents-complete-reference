# PrivateGPT — Code review request (coding-and-development)

[PrivateGPT overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for PrivateGPT

PrivateGPT is open-source private AI API layer for local models: document ingestion, retrieval with citations (RAG), tools, MCP connectors and database/CSV access behind a Claude-style messages API — a developer backend, not a general-purpose assistant. This coding-and-development guide is written for that shape and ties directly to your integration with coding tools work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current integration with coding tools setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product
- It runs no models itself: you must provision, size and maintain an inference server plus an embedding model, and answer quality is capped by the local models you can afford to run
- No OAuth or organisation management in the open layer (per the project's compatibility table); multi-user governance means building it yourself or buying Zylon
- Vendor claims are documented claims, not independent tests.
