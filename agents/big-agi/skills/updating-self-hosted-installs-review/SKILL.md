---
name: updating-self-hosted-installs-review
description: "Updating self-hosted installs with Big-AGI (review pass)."
---

# Big-AGI — Updating self-hosted installs review

[Big-AGI overview](../../README.md) | [All agents](../../../README.md) | [Repository home](../../../../README.md)

## When to use this

Review and improve this when you want to handle updating self-hosted installs with Big-AGI. It is written for Big-AGI's actual shape — open-source multi-model AI workspace for experts: switch models mid-chat with your own API keys or local servers, compare models side by side in Beam, and self-host or use the hosted free/Pro tiers — not as a generic chatbot exercise. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs to prepare

- The goal in one sentence, plus what "done" looks like
- The facts only you know: dates, names, constraints, budget or time limit
- Any source material the answer must stay faithful to
- What must never happen without your explicit approval

## Steps

1. State the goal, constraints and deadline in one message.
2. Prepare the inputs listed above; remove secrets and other people's private data.
3. Run the task in a small first pass and read the result critically.
4. Correct course explicitly; name what to keep and what to change.
5. Save the useful output where you will actually find it again.

## Approval gate

Anything that spends money, sends a message in your name, changes an account or booking, or shares private data waits for your explicit yes. For Big-AGI specifically: approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f.

## Evidence of done

- The output itself, saved or linked, not a promise that it exists
- Names, dates and numbers checked against your own records
- Open questions listed instead of silently guessed

## Limits

- Approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f
- Free software, paid inference: every hosted model call is billed to your own provider keys, and Beam multiplies that cost by the number of models compared
- Self-hosting means you own updates, backups, access control and key storage; there is no managed safety net on the open tier
- Vendor capability claims are documented claims, not independent tests; verify on low-stakes work first. NOT VERIFIED where marked.

## Worked example

The ask, stated plainly: "Help me with updating self-hosted installs." You add the facts only you know, a deadline, and what must wait for your approval. Big-AGI does the reversible steps first and reports options and evidence before any committing step. What comes back is an output you can check in under a minute — a draft, list, plan or file — plus open questions named instead of guessed. The task counts as done only when the output matches the brief; a confident summary alone never closes it.

## Failure modes and recovery

- **Vague brief, vague result.** Recovery: restate the goal, constraints and evidence of done in one message; ask for the missing specifics.
- **Confident wrong detail.** Names, dates, prices or links invented or stale. Recovery: check against primary sources, correct explicitly, and re-verify before acting on anything that costs money or trust.
- **Scope creep past the approval gate.** Recovery: stop, undo what is reversible, and tighten the standing rule before any retry.

## Verification checklist

- [ ] Output present and checked against your own records
- [ ] Approval gate respected for spending, sending, deleting, sharing
- [ ] Names, dates and numbers verified at the source
- [ ] Open items and NOT VERIFIED claims listed explicitly
- [ ] Useful output saved where you will find it again

## Safety boundaries

- No passwords, one-time codes, card numbers or identity documents in chat or connected tools.
- Other people's private data stays out unless they consented.
- Anything irreversible waits for your explicit yes; silence is not approval.

## Documented capability grounding

This skill uses only the documented surface in [capabilities](../../capabilities.md), checked 2027-01-01. Anything beyond that surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it. Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full.
