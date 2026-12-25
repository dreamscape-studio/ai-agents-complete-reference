---
name: shared-login-audit
description: Inventory every sign-in living on the shared computer and who can reach it.
---

# Shared login audit

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Inventory every sign-in living on the shared computer and who can reach it. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Connected apps; browser sign-ins; password-manager entries

## Procedure

1. List each account, why it was connected, and which bots use it
2. Flag accounts no bot needs
3. Remove or sign out of stale sessions where the product allows
4. Record how to revoke each connection outside grok bot

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Login register with purpose, Bots using it, and revocation path. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

Invented example, using this skill exactly as written — inventory every sign-in living on the shared computer and who can reach it:

- **Input:** connected apps, browser sign-ins, and password-manager entries — concretely, an access list for Copperline Media as of Monday 7 September, naming nine people, one of whom left last month.
- **Run:** the run follows the steps above, beginning: list each account, why it was connected, and which bots use it; the step that decides quality here is: remove or sign out of stale sessions where the product allows.
- **Output:** the finished result of shared login audit for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Priya Nair instead of guessed.
- **Human gate:** Priya Nair reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Stale access nobody revoked.** Symptom: a person or tool that no longer needs access still has it, because removal depended on someone remembering. Recovery: diff the current access list against the intended one, revoke the difference, and re-check after revoking rather than trusting the click.
- **Scope in words, not in fact.** Symptom: a boundary described in instructions is treated as isolation, while the underlying account, files, or sign-ins are still shared. Recovery: verify the boundary in the product's own settings and sharing lists; where the product cannot enforce it, say so plainly.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "remove or sign out of stale sessions where the product allows" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: connected apps.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Login register with purpose, Bots using it, and revocation path.
- [ ] The final access, membership, or settings list is read back from the product itself and matches the intended list name by name.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Passwords, one-time codes, and recovery keys never enter a chat, brief, or shared file; sign-in steps that need the human stay with the human.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "The trust boundary"): anything connected — email, calendar, messages, payments, files, saved logins — becomes part of the agent's working surface, so broad access is a decision with consequences, not a setup checkbox.
- Least access for this job: the following are in scope — connected apps, browser sign-ins, and password-manager entries — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents approval requests and Auto-review for risky actions — allow once, allow always, or deny. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The trust boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

Separate Bots are not a security boundary; one compromised instruction can reach shared sign-ins.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
