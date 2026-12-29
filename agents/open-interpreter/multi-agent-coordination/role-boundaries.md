# Open Interpreter — Role boundaries (multi-agent-coordination)

[Open Interpreter overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Open Interpreter

Open Interpreter is open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app. This multi-agent-coordination guide is written for that shape and ties directly to your acp editor integration work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current acp editor integration setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write what each agent must never do, in one line each.
2. Put money, identity and sending behind one named owner.
3. Test a boundary with a tempting out-of-role request.
4. Log boundary hits; repeated hits mean redraw the line.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals.

## Evidence of done

- The role boundaries artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals
- Prompt injection via repository instructions, web content, MCP tools or skills can steer the agent; least privilege and review remain necessary
- Quality depends heavily on the chosen model and harness; low-cost models are less reliable on ambiguous long-horizon work
- Vendor claims are documented claims, not independent tests.
