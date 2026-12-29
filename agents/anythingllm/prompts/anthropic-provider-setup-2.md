# AnythingLLM — Anthropic Provider Setup (advanced variant) (prompt)

[AnythingLLM overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for AnythingLLM

AnythingLLM is a local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments. This prompt guide is written for that shape and ties directly to your anthropic provider setup — advanced variant work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current anthropic provider setup — advanced variant setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Revisit anthropic provider setup after the basic pass works: name what still fails or costs too much.
2. Add the hard cases: missing inputs, conflicting sources, tight deadlines.
3. Tighten the approval gate for the advanced variant and log every override.
4. Compare against the basic version on the same real example and keep the better one.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key
- Hosted Cloud does not support custom coded agents or MCP servers, according to the official limitations page
- Multi-user permissioning, custom roles, white-labeling, and the embeddable widget are Docker-version features rather than desktop features
- Vendor claims are documented claims, not independent tests.

## Copy-ready prompt

```text
Help me with anthropic provider setup.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

## Hard cases for this variant

- **Missing input:** the key fact for anthropic provider setup is absent — ask once, name exactly what is missing, do not guess it.
- **Conflicting sources:** two sources disagree — show both, rank by source priority, escalate the tie.
- **Tight deadline:** state what can be done safely in the time left and what must wait.
- **Approval pressure:** a committing step is requested without a clear yes — stop at the gate and log the override request.
