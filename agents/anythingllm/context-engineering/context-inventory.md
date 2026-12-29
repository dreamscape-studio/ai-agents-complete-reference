# AnythingLLM — Context inventory (context-engineering)

[AnythingLLM overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for AnythingLLM

AnythingLLM is a local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments. This context-engineering guide is written for that shape and ties directly to your anthropic provider setup work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current anthropic provider setup setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every context source actually sent: system text, history, files, memory, tool results.
2. Mark each source owner, freshness and sensitivity.
3. Remove any source nobody can explain.
4. Re-run one known task and confirm quality held.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key.

## Evidence of done

- The context inventory artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key
- Hosted Cloud does not support custom coded agents or MCP servers, according to the official limitations page
- Multi-user permissioning, custom roles, white-labeling, and the embeddable widget are Docker-version features rather than desktop features
- Vendor claims are documented claims, not independent tests.
