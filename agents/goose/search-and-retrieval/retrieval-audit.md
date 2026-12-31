# goose — Retrieval audit (search-and-retrieval)

[goose overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for goose

goose is open-source local general-purpose AI agent with desktop app, CLI and API, MCP-native and model-agnostic. This search-and-retrieval guide is written for that shape and ties directly to your api server mode work: use the documented surface, not a demo. Checked 2026-12-31; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current api server mode setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Test retrieval with known-answer questions.
2. Measure misses: facts present but not found.
3. Fix indexing and naming before adding more content.
4. Repeat the audit after every big import.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: it can run real shell commands: wrong approvals can damage files or leak data; review before allowing.

## Evidence of done

- The retrieval audit artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- It can run real shell commands: wrong approvals can damage files or leak data; review before allowing
- Quality and cost depend entirely on the model you connect; local models may be weaker
- No hosted service: installation, updates and provider keys are yours to manage
- Vendor claims are documented claims, not independent tests.
