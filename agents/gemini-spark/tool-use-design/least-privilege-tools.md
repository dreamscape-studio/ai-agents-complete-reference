# Gemini Spark — Least privilege tools (tool-use-design)

[Gemini Spark overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Gemini Spark

Gemini Spark is managed cloud personal agent inside the Gemini app (mobile, Mac, web). This tool-use-design guide is written for that shape and ties directly to your chrome flight booking handoff work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current chrome flight booking handoff setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every tool the agent may call and what each can change, spend or send.
2. Grant the narrowest tool that does the job; read-only before write access.
3. Dry-run or preview before any tool call that commits, sends or deletes.
4. Verify tool output against a primary source before acting on it.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: up to 15 tasks running at a given time; a schedule will not run while 15 are already running..

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Up to 15 tasks running at a given time; a schedule will not run while 15 are already running.
- Compute-based usage limits factor in prompt complexity, features used, and chat length; limits refresh every five hours until a weekly cap (May 2026 subscription post) and increase with higher subscriptions.
- Eligibility: 18+, personal Google Account, History on; excluded regions as above.
- Vendor claims are documented claims, not independent tests.
