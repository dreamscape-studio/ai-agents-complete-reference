# OpenHands — Codebase onboarding (coding-and-development)

[OpenHands overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for OpenHands

OpenHands is open-source platform for AI coding agents: run an autonomous software-development agent in a sandboxed workspace locally, self-hosted, or in OpenHands Cloud, with your own model keys. This coding-and-development guide is written for that shape and ties directly to your ui mockup prompts work: use the documented surface, not a demo. Checked 2027-01-02; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current ui mockup prompts setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Map the entry points, build command and test command before changing anything.
2. Read the README, contribution guide and recent commits for local conventions.
3. Trace one real request or feature end to end and note the files it touches.
4. Write down open questions and verify each against code, not assumptions.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: the agent runs code and shell commands in its sandbox — review diffs and test results before merging, and never give it production credentials.

## Evidence of done

- The codebase onboarding artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Approval caution: the agent runs code and shell commands in its sandbox — review diffs and test results before merging, and never give it production credentials
- Free software, paid inference: model calls are billed to your own provider keys, and long autonomous runs can consume large token budgets
- Self-hosting means you own updates, backups, sandbox isolation and key storage; the open tier has no managed safety net
- Vendor claims are documented claims, not independent tests.
