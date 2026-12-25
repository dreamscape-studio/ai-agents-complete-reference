---
name: grok-bot-browser-task-briefing-skill
description: Brief browser tasks with site, goal, gate, and evidence required. Use with Grok Bot via the named Bot.
---

# Browser task briefing skill — Grok Bot

[Grok Bot reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Brief browser tasks with site, goal, gate, and evidence required.

## Inputs

- site list
- task goal

## Steps

1. Write the skill as a contract: inputs, steps, browser task brief, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

The subscription owner approves tier changes and top-ups. Bot use draws from a shared weekly usage pool that other Grok activity can consume, so check the pool before long routines.

## Evidence of completion

- The browser task brief exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the browser task brief were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final browser task brief are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): brief browser tasks with site, goal, gate, and evidence required.

- **Input:** site list and task goal — concretely, a small job against a test copy of the Kite & Co setup, with one known-good example to match and a rollback note written before starting.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, browser task brief, gate, and evidence; the step that decides quality here is: keep it narrow; a skill that does everything routes badly and reviews worse.
- **Output:** browser task brief for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Sara Lindqvist instead of guessed.
- **Human gate:** Sara Lindqvist approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Works on the demo, breaks on real data.** Symptom: the happy path passes while empty, duplicate, or malformed real inputs crash or corrupt the result. Recovery: run the known-good example plus one empty and one malformed case, and keep the rollback path tested, not theoretical.
- **Broad permission granted for a narrow job.** Symptom: a connector, terminal, or automation ends up able to read or change far more than this task needs. Recovery: scope access to the named folders, accounts, and actions, and revoke or narrow it when the job ends.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: site list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] The browser task brief exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the browser task brief were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final browser task brief are filed together so the run can be reproduced or audited.
- [ ] The result is reproduced from the recorded inputs and instruction, and the test cases — including the failing ones — are shown, not summarised away.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No production system, live account, or irreversible command is touched from this skill without a separate explicit approval naming the exact action.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "The trust boundary"): anything connected — email, calendar, messages, payments, files, saved logins — becomes part of the agent's working surface, so broad access is a decision with consequences, not a setup checkbox.
- Least access for this job: the following are in scope — site list and task goal — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: the subscription owner approves tier changes and top-ups.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents browser, filesystem, shell/terminal, and computer use on the persistent cloud computer shared by all Bots on the account. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The trust boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
