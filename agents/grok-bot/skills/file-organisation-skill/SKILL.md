---
name: grok-bot-file-organisation-skill
description: Organise cloud computer files by Bot, project, and sensitivity. Use with Grok Bot via the named Bot.
---

# File organisation skill — Grok Bot

[Grok Bot reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Organise cloud computer files by Bot, project, and sensitivity.

## Inputs

- folder tree
- naming rules

## Steps

1. Write the skill as a contract: inputs, steps, organisation map, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

Approve exactly which files, mailboxes, and accounts a Bot may touch. Some sign-in steps still need the human: passkeys, some CAPTCHAs, QR or device approvals, and bank verification.

## Evidence of completion

- The organisation map exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the organisation map were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final organisation map are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — organise cloud computer files by Bot, project, and sensitivity:

- **Input:** folder tree and naming rules — concretely, a file with 3909 rows, three inconsistent date formats, and one column where Mossfield School is spelled two ways.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, organisation map, gate, and evidence; the step that decides quality here is: keep it narrow; a skill that does everything routes badly and reviews worse.
- **Output:** organisation map for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Priya Nair instead of guessed.
- **Human gate:** Priya Nair reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Silent row loss.** Symptom: cleaning or deduplication drops rows that were legitimate repeats, and the row count quietly shrinks. Recovery: record row counts before and after every transformation and explain every removed row by rule, not by total.
- **Formula that looks right, computes wrong.** Symptom: a copied formula keeps an absolute reference to the first row, so later rows repeat an early value. Recovery: test formulas on the first, a middle, and the last row against hand-computed values before trusting the column.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: folder tree.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] The organisation map exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the organisation map were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final organisation map are filed together so the run can be reproduced or audited.
- [ ] Row counts, column totals, and three hand-checked cells agree between the original file and the result.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Work on a copy, never the only original; the untouched source file is kept so any transformation can be undone or audited.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — folder tree and naming rules — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: approve exactly which files, mailboxes, and accounts a Bot may touch.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents browser, filesystem, shell/terminal, and computer use on the persistent cloud computer shared by all Bots on the account. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Limits and NOT VERIFIED

- Data residency, sub-processors, and training use are NOT VERIFIED here; check current official docs before connecting regulated material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
