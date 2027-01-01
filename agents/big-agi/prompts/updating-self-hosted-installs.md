# Big-AGI — Updating self-hosted installs (prompt)

[Big-AGI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Big-AGI

Big-AGI is open-source multi-model AI workspace for experts: switch models mid-chat with your own API keys or local servers, compare models side by side in Beam, and self-host or use the hosted free/Pro tiers. This prompt guide is written for that shape and ties directly to your updating self-hosted installs work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current updating self-hosted installs setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State the goal for updating self-hosted installs in one sentence, with constraints and a deadline.
2. Prepare the inputs only you know; remove secrets and other people's private data.
3. Run a small first pass with Big-AGI and read the result critically.
4. Correct course explicitly: name what to keep and what to change.
5. Save the useful output where you will actually find it again.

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
Help me with updating self-hosted installs.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
