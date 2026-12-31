# Open Interpreter — Web search strategy (search-and-retrieval)

[Open Interpreter overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Open Interpreter

Open Interpreter is open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app. This search-and-retrieval guide is written for that shape and ties directly to your workspace write sandboxing work: use the documented surface, not a demo. Checked 2026-12-31; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current workspace write sandboxing setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State the question and what answer would change your decision.
2. Search primary sources first, then commentary.
3. Record queries that worked so the search is repeatable.
4. Stop when new results repeat known facts.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals.

## Evidence of done

- The web search strategy artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals
- Prompt injection via repository instructions, web content, MCP tools or skills can steer the agent; least privilege and review remain necessary
- Quality depends heavily on the chosen model and harness; low-cost models are less reliable on ambiguous long-horizon work
- Vendor claims are documented claims, not independent tests.
