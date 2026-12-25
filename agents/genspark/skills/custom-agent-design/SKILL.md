---
name: genspark-custom-agent-design
description: Use Genspark to produce a custom agent specification with role, tools, guardrails and example tasks, with credit budgeting and source checking built in.
---

# Custom Agent Design with Genspark

> Unofficial community reference, checked 2026-12-25. Original writing under the repository MIT licence. Genspark capabilities below are documented claims, not independent proof; unconfirmed items are marked NOT VERIFIED. In-product pricing and limits win over this page.

## When this skill applies

Choose this when the same kind of deliverable recurs and you want a repeatable, credit-aware routine. The target output is a custom agent specification with role, tools, guardrails and example tasks.

## Inputs to gather first

- The repeated job, its inputs, and actions that always need approval
- Your credit ceiling for this job and which mode (Free Quota-eligible or credit-consuming) you expect to use.
- The approval gate: what Genspark may finish alone, and what waits for your explicit yes.

## Workflow

1. Write the brief in one paragraph: audience, deliverable, deadline, and the decision or action the output must support.
2. Ask for an outline or plan first and approve it before full generation; outlines are cheap, regenerations are not.
3. Generate the first full version of a custom agent specification with role, tools, guardrails and example tasks, keeping source material you supplied separate from anything retrieved.
4. Run a source pass: every load-bearing claim gets a dated, openable source, or is rewritten as an opinion or removed.
5. Run an acceptance pass against the checks below, then request one targeted revision listing exact fixes, not a vague redo.
6. Export both the final file and the editable source, and record credits spent beside the deliverable.

## Acceptance checks

- Spec includes refusal behaviour and an escalation path, not just happy paths
- The file opens outside Genspark and survives being forwarded to its real audience.
- Unknowns are marked as unknown; nothing plausible-sounding fills a gap silently.

## Credit discipline

Custom Agents multiply whatever instruction quality you give them; test on low stakes first. Estimate cost before starting, prefer Free Quota-eligible modes for drafts where the plan allows, and stop a run that is producing volume instead of the agreed artefact.

## Stop conditions

Stop and take over manually if sources cannot be opened, if the output invents numbers or references, or if the next step would send, publish, book or spend without your approval.
