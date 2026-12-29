# Jan — Troubleshooting logs and issue reports (prompt)

[Jan overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Jan

Jan is open-source local-first desktop AI assistant and model runner (Apache-2.0). This prompt guide is written for that shape and ties directly to your troubleshooting logs and issue reports work: use the documented surface, not a demo. Checked 2026-12-27; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current troubleshooting logs and issue reports setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State the goal for troubleshooting logs and issue reports in one sentence, with constraints and a deadline.
2. Prepare the inputs only you know; remove secrets and other people's private data.
3. Run a small first pass with Jan and read the result critically.
4. Correct course explicitly: name what to keep and what to change.
5. Save the useful output where you will actually find it again.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS
- Offline applies to local-model use; cloud providers, web search/fetch, downloads and external MCP services send data outside the machine
- Principally single-user desktop; no official mobile or multi-user team edition verified
- Vendor claims are documented claims, not independent tests.

## Copy-ready prompt

```text
Help me with troubleshooting logs and issue reports.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
