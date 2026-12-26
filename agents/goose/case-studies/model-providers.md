# goose — Illustrative case study: Model providers

[goose overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## When to use this

Use this when you want to choose and configure a cloud model provider with goose. It is written for
goose's actual shape — open-source local general-purpose ai agent with desktop app, cli and api, mcp-native and model-agnostic — not as a generic chatbot
exercise. Checked 2026-12-26; unconfirmed product claims are marked NOT VERIFIED.

## Inputs to prepare

- The goal in one sentence, plus what "done" looks like
- The facts only you know: dates, names, constraints, budget or time limit
- Any source material the answer must stay faithful to
- What must never happen without your explicit approval

## Steps

1. Define the outcome and the evidence that proves it.
2. Prepare inputs; keep secrets and private data out.
3. Execute in a small first pass and inspect the result.
4. Correct explicitly, then repeat at full size.
5. Record what worked so the next run starts ahead.

## Approval gate

Anything that spends money, sends a message in your name, changes an
account or booking, or shares private data waits for your explicit yes.
For goose specifically: it can run real shell commands: wrong approvals can damage files or leak data; review before allowing.

## Evidence of done

- The output itself, saved or linked, not a promise that it exists
- Names, dates and numbers checked against your own records
- Open questions listed instead of silently guessed

## Limits

- Quality and cost depend entirely on the model you connect; local models may be weaker
- No hosted service: installation, updates and provider keys are yours to manage
- Vendor capability claims are documented claims, not independent tests;
  verify on low-stakes work first. NOT VERIFIED where marked.
