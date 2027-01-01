---
name: long-conversation-compression-review
description: "Long conversation compression with NextChat (review pass)."
---

# NextChat — Long conversation compression review

[NextChat overview](../../README.md) | [All agents](../../../README.md) | [Repository home](../../../../README.md)

## When to use this

Review and improve this when you want to handle long conversation compression with NextChat. It is written for NextChat's actual shape — open-source multi-provider AI chat client for web, desktop and mobile: one-click or Docker deployment with your own API keys, prompt masks, plugins, artifacts and optional MCP — with a stale-release security warning (see limits) — not as a generic chatbot exercise. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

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

Anything that spends money, sends a message in your name, changes an account or booking, or shares private data waits for your explicit yes. For NextChat specifically: dO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment.

## Evidence of done

- The output itself, saved or linked, not a promise that it exists
- Names, dates and numbers checked against your own records
- Open questions listed instead of silently guessed

## Limits

- DO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment
- Release cadence is a risk in itself: no tagged release since 2025-07-29 while main keeps changing, so pinning to a release and tracking main are both maintenance burdens
- Access control is a shared access code, not per-user accounts; anyone with the code can spend your API keys
- Vendor capability claims are documented claims, not independent tests; verify on low-stakes work first. NOT VERIFIED where marked.

## Worked example

The ask, stated plainly: "Help me with long conversation compression." You add the facts only you know, a deadline, and what must wait for your approval. NextChat does the reversible steps first and reports options and evidence before any committing step. What comes back is an output you can check in under a minute — a draft, list, plan or file — plus open questions named instead of guessed. The task counts as done only when the output matches the brief; a confident summary alone never closes it.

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
