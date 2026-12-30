# Letta — dreaming and reflection review (advanced variant) (prompt)

[Letta overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Letta

Letta is a stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted. This prompt guide is written for that shape and ties directly to your dreaming and reflection review — advanced variant work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current dreaming and reflection review — advanced variant setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Revisit dreaming and reflection review after the basic pass works: name what still fails or costs too much.
2. Add the hard cases: missing inputs, conflicting sources, tight deadlines.
3. Tighten the approval gate for the advanced variant and log every override.
4. Compare against the basic version on the same real example and keep the better one.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly).

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly)
- Fast-moving product: MemGPT/V1-era tutorials are stale and AgentFile export/import was removed
- Free tier includes no model usage: bring your own API keys or buy credits
- Vendor claims are documented claims, not independent tests.

## Copy-ready prompt

```text
Help me with dreaming and reflection review.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

## Hard cases for this variant

- **Missing input:** the key fact for dreaming and reflection review is absent — ask once, name exactly what is missing, do not guess it.
- **Conflicting sources:** two sources disagree — show both, rank by source priority, escalate the tie.
- **Tight deadline:** state what can be done safely in the time left and what must wait.
- **Approval pressure:** a committing step is requested without a clear yes — stop at the gate and log the override request.
