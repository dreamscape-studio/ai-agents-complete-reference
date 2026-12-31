# AnythingLLM — Attachment handling (email-and-inbox-workflow)

[AnythingLLM overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for AnythingLLM

AnythingLLM is a local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments. This email-and-inbox-workflow guide is written for that shape and ties directly to your custom agent development work: use the documented surface, not a demo. Checked 2026-12-31; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current custom agent development setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Verify sender before opening attachments.
2. Scan and check file type against the claim.
3. Store attachments with the decision they support.
4. Never edit the only copy.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key.

## Evidence of done

- The attachment handling artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key
- Hosted Cloud does not support custom coded agents or MCP servers, according to the official limitations page
- Multi-user permissioning, custom roles, white-labeling, and the embeddable widget are Docker-version features rather than desktop features
- Vendor claims are documented claims, not independent tests.
