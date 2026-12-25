---
name: terminal-task-safety
description: Let a Bot use the shell on the cloud computer without endangering shared files.
---

# Terminal task safety

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Let a Bot use the shell on the cloud computer without endangering shared files. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Commands needed; folders in scope; backup state

## Procedure

1. Confine work to the bot's own folder
2. Forbid destructive or recursive commands without approval
3. Require the bot to show the command before running anything irreversible
4. Keep exports of important outputs outside the cloud computer

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Command log with outputs and no out-of-scope changes. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

One concrete run, with invented data, of the job above — let a Bot use the shell on the cloud computer without endangering shared files:

- **Input:** commands needed, folders in scope, and backup state — concretely, a small job against a test copy of the Northwind Traders setup, with one known-good example to match and a rollback note written before starting.
- **Run:** the run follows the steps above, beginning: confine work to the bot's own folder; the step that decides quality here is: require the bot to show the command before running anything irreversible.
- **Output:** the finished result of terminal task safety, covering the case above, with Priya Nair named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Priya Nair reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Works on the demo, breaks on real data.** Symptom: the happy path passes while empty, duplicate, or malformed real inputs crash or corrupt the result. Recovery: run the known-good example plus one empty and one malformed case, and keep the rollback path tested, not theoretical.
- **Broad permission granted for a narrow job.** Symptom: a connector, terminal, or automation ends up able to read or change far more than this task needs. Recovery: scope access to the named folders, accounts, and actions, and revoke or narrow it when the job ends.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "require the bot to show the command before running anything irreversible" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: commands needed.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Command log with outputs and no out-of-scope changes.
- [ ] The result is reproduced from the recorded inputs and instruction, and the test cases — including the failing ones — are shown, not summarised away.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No production system, live account, or irreversible command is touched from this skill without a separate explicit approval naming the exact action.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "The trust boundary"): anything connected — email, calendar, messages, payments, files, saved logins — becomes part of the agent's working surface, so broad access is a decision with consequences, not a setup checkbox.
- Least access for this job: the following are in scope — commands needed, folders in scope, and backup state — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents browser, filesystem, shell/terminal, and computer use on the persistent cloud computer shared by all Bots on the account. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The trust boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

The terminal can delete the shared folder faster than any Bot can rebuild it.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
