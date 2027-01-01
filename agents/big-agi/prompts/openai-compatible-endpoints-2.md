# Big-AGI — OpenAI-compatible endpoints (advanced variant) (prompt)

[Big-AGI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Big-AGI

Big-AGI is open-source multi-model AI workspace for experts: switch models mid-chat with your own API keys or local servers, compare models side by side in Beam, and self-host or use the hosted free/Pro tiers. This prompt guide is written for that shape and ties directly to your openai-compatible endpoints — advanced variant work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current openai-compatible endpoints — advanced variant setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Revisit openai-compatible endpoints after the basic pass works: name what still fails or costs too much.
2. Add the hard cases: missing inputs, conflicting sources, tight deadlines.
3. Tighten the approval gate for the advanced variant and log every override.
4. Compare against the basic version on the same real example and keep the better one.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f
- Free software, paid inference: every hosted model call is billed to your own provider keys, and Beam multiplies that cost by the number of models compared
- Self-hosting means you own updates, backups, access control and key storage; there is no managed safety net on the open tier
- Vendor claims are documented claims, not independent tests.

## Copy-ready prompt

```text
Help me with openai-compatible endpoints.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

## Hard cases for this variant

- **Missing input:** the key fact for openai-compatible endpoints is absent — ask once, name exactly what is missing, do not guess it.
- **Conflicting sources:** two sources disagree — show both, rank by source priority, escalate the tie.
- **Tight deadline:** state what can be done safely in the time left and what must wait.
- **Approval pressure:** a committing step is requested without a clear yes — stop at the gate and log the override request.
