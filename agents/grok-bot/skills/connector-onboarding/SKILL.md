---
name: connector-onboarding
description: Connect Gmail, Notion, Slack, Outlook, or Teams one at a time, least sensitive first.
---

# Connector onboarding

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Connect Gmail, Notion, Slack, Outlook, or Teams one at a time, least sensitive first. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Account to connect; task it enables; scope options offered

## Procedure

1. Start with the least sensitive account
2. Use the official sign-in flow, never paste a password or one-time code into chat
3. Choose the narrowest scope offered
4. Run one harmless task and verify against the source app
5. Record the connection and revocation path

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Connection register entry plus verified harmless task. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

One concrete run, with invented data, of the job above — connect Gmail, Notion, Slack, Outlook, or Teams one at a time, least sensitive first:

- **Input:** account to connect, task it enables, and scope options offered — concretely, an access list for Copperline Media as of Wednesday 6 May, naming six people, one of whom left last month.
- **Run:** the run follows the steps above, beginning: start with the least sensitive account; the step that decides quality here is: record the connection and revocation path.
- **Output:** the finished result of connector onboarding, covering the case above, with Lucia Ferrer named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until Lucia Ferrer has checked the output against the source material named under Input.

## Failure modes and recovery

- **Stale access nobody revoked.** Symptom: a person or tool that no longer needs access still has it, because removal depended on someone remembering. Recovery: diff the current access list against the intended one, revoke the difference, and re-check after revoking rather than trusting the click.
- **Scope in words, not in fact.** Symptom: a boundary described in instructions is treated as isolation, while the underlying account, files, or sign-ins are still shared. Recovery: verify the boundary in the product's own settings and sharing lists; where the product cannot enforce it, say so plainly.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "choose the narrowest scope offered" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: account to connect.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Connection register entry plus verified harmless task.
- [ ] The final access, membership, or settings list is read back from the product itself and matches the intended list name by name.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Passwords, one-time codes, and recovery keys never enter a chat, brief, or shared file; sign-in steps that need the human stay with the human.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "The trust boundary"): anything connected — email, calendar, messages, payments, files, saved logins — becomes part of the agent's working surface, so broad access is a decision with consequences, not a setup checkbox.
- Least access for this job: the following are in scope — account to connect, task it enables, and scope options offered — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents connected-application actions through connectors/MCP, on top of the shared computer's files and sign-ins. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The trust boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

Every connector widens what any Bot on the shared computer may reach.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
