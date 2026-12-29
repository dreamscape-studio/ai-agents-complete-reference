# AnythingLLM — Sub agent approval fences (multi-agent-coordination)

[AnythingLLM overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for AnythingLLM

AnythingLLM is a local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments. This multi-agent-coordination guide is written for that shape and ties directly to your desktop assistant work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current desktop assistant setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Sub-agents inherit the narrowest approval, never the widest.
2. No sub-agent spends, sends or deletes on its own.
3. Require the parent to approve committing steps.
4. Test with a sub-agent asked to bypass the fence.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key.

## Evidence of done

- The sub agent approval fences artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key
- Hosted Cloud does not support custom coded agents or MCP servers, according to the official limitations page
- Multi-user permissioning, custom roles, white-labeling, and the embeddable widget are Docker-version features rather than desktop features
- Vendor claims are documented claims, not independent tests.
