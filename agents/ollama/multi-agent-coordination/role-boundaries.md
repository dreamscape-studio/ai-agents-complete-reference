# Ollama — Role boundaries (multi-agent-coordination)

[Ollama overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Ollama

Ollama is local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models. This multi-agent-coordination guide is written for that shape and ties directly to your claude code with local models work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current claude code with local models setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write what each agent must never do, in one line each.
2. Put money, identity and sending behind one named owner.
3. Test a boundary with a tempting out-of-role request.
4. Log boundary hits; repeated hits mean redraw the line.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it.

## Evidence of done

- The role boundaries artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- Local quality and speed are bounded by the user's RAM, VRAM and CPU/GPU; large models may not fit or may run slowly on consumer hardware
- Model licences vary by model and are separate from Ollama's MIT licence; check each model's terms before commercial use
- Vendor claims are documented claims, not independent tests.
