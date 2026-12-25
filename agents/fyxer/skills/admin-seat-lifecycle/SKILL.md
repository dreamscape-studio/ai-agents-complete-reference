---
name: fyxer-admin-seat-lifecycle
description: Run seat joiner, mover, and leaver steps so access follows role changes automatically. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Admin seat lifecycle — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Run seat joiner, mover, and leaver steps so access follows role changes automatically.

## Inputs

- seat register
- HR triggers

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the seat lifecycle record, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

The account owner connects only their own Gmail or Outlook inbox and calendar. Shared or group mailboxes are unsupported; do not work around that by connecting a shared account as if it were personal.

## Evidence of completion

- The seat lifecycle record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the seat lifecycle record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final seat lifecycle record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): run seat joiner, mover, and leaver steps so access follows role changes automatically.

- **Input:** seat register and HR triggers — concretely, an access list for Mossfield School as of Tuesday 14 April, naming fourteen people, one of whom left last month.
- **Run:** the run follows the steps above, beginning: give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the seat lifecycle record, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** seat lifecycle record for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Tom Okafor instead of guessed.
- **Human gate:** Tom Okafor reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Stale access nobody revoked.** Symptom: a person or tool that no longer needs access still has it, because removal depended on someone remembering. Recovery: diff the current access list against the intended one, revoke the difference, and re-check after revoking rather than trusting the click.
- **Scope in words, not in fact.** Symptom: a boundary described in instructions is treated as isolation, while the underlying account, files, or sign-ins are still shared. Recovery: verify the boundary in the product's own settings and sharing lists; where the product cannot enforce it, say so plainly.
- **Fixing the output, not the instruction.** Symptom: each run is hand-corrected in the same place because the underlying instruction was never updated. Recovery: record every correction as an instruction or scope change, version it with date and owner, and re-run to prove the fix.
- **Stale or wrong input: seat register.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The seat lifecycle record exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the seat lifecycle record were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final seat lifecycle record are filed together so the run can be reproduced or audited.
- [ ] The final access, membership, or settings list is read back from the product itself and matches the intended list name by name.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Passwords, one-time codes, and recovery keys never enter a chat, brief, or shared file; sign-in steps that need the human stay with the human.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Team privacy boundary"): teammates and admins cannot see your inbox, drafts, categories, or recordings unless shared or invited, so the risk surface is exactly what you share — review membership and revoke promptly.
- Least access for this job: the following are in scope — seat register and HR triggers — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: the account owner connects only their own Gmail or Outlook inbox and calendar.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("What it is not") documents the documented limits — not a CRM or project-management replacement, no Apple Mail yet, shared mailboxes unsupported — which bound what this skill can promise. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Team privacy boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Exact OAuth scopes are NOT VERIFIED from public official pages; review them on the consent screen during procurement.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
