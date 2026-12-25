---
name: fyxer-space-naming-and-ownership
description: Name Spaces so owners, clients, and sensitivity are obvious, and assign one owner per Space. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Space naming and ownership — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Name Spaces so owners, clients, and sensitivity are obvious, and assign one owner per Space.

## Inputs

- Space list
- owner roster

## Steps

1. Write the skill as a contract: inputs, steps, Space naming standard, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

The Space or thread owner approves the exact recipient list before anything is shared. Viewers sign in free and read-only, but read access to client mail and meeting notes is still disclosure; remove anyone who no longer needs it.

## Evidence of completion

- The Space naming standard exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the Space naming standard were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final Space naming standard are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Invented example, using this skill exactly as written — name Spaces so owners, clients, and sensitivity are obvious, and assign one owner per Space:

- **Input:** space list and owner roster — concretely, an access list for Fernwood Clinic as of Wednesday 6 May, naming six people, one of whom left last month.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, Space naming standard, gate, and evidence; the step that decides quality here is: review after ten uses or one bad failure, whichever comes first.
- **Output:** Space naming standard for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Elena Rossi instead of guessed.
- **Human gate:** Elena Rossi approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Stale access nobody revoked.** Symptom: a person or tool that no longer needs access still has it, because removal depended on someone remembering. Recovery: diff the current access list against the intended one, revoke the difference, and re-check after revoking rather than trusting the click.
- **Scope in words, not in fact.** Symptom: a boundary described in instructions is treated as isolation, while the underlying account, files, or sign-ins are still shared. Recovery: verify the boundary in the product's own settings and sharing lists; where the product cannot enforce it, say so plainly.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: space list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The Space naming standard exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the Space naming standard were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final Space naming standard are filed together so the run can be reproduced or audited.
- [ ] The final access, membership, or settings list is read back from the product itself and matches the intended list name by name.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Passwords, one-time codes, and recovery keys never enter a chat, brief, or shared file; sign-in steps that need the human stay with the human.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Team privacy boundary"): teammates and admins cannot see your inbox, drafts, categories, or recordings unless shared or invited, so the risk surface is exactly what you share — review membership and revoke promptly.
- Least access for this job: the following are in scope — space list and owner roster — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: the Space or thread owner approves the exact recipient list before anything is shared.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Spaces and Flows") documents a Space gathering one client, deal, or project's mail and meetings, and Flows running recurring plain-language routines on a schedule or trigger. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Team privacy boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Exact Viewer permissions per artefact type are NOT VERIFIED here; test with a non-sensitive Space before sharing client material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
