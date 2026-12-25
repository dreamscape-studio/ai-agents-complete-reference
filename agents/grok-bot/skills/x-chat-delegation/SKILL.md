---
name: x-chat-delegation
description: Use X Chat or tagging @bot on X for quick tasks while keeping sensitive work elsewhere.
---

# Delegating through X Chat and @bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Use X Chat or tagging @bot on X for quick tasks while keeping sensitive work elsewhere. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Task type; audience of the surface; data sensitivity

## Procedure

1. Reserve public or semi-public surfaces for low-sensitivity tasks
2. Move account, money, and personal-data work to the app
3. Confirm which bot picked up the task
4. Verify the result in the app before acting on it

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Task confirmed in the app with evidence. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

One concrete run, with invented data, of the job above — use X Chat or tagging @bot on X for quick tasks while keeping sensitive work elsewhere:

- **Input:** task type, audience of the surface, and data sensitivity — concretely, a thread from David Chen at Kite & Co received Monday 9 March, containing one direct question, one implied deadline, and one attachment.
- **Run:** the run follows the steps above, beginning: reserve public or semi-public surfaces for low-sensitivity tasks; the step that decides quality here is: verify the result in the app before acting on it.
- **Output:** the finished result of delegating through x chat and @bot, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** David Chen reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Confident draft, wrong commitment.** Symptom: the drafted reply sounds fluent but promises a date, price, or scope that the source thread never agreed. Recovery: check every commitment in the draft against the source thread before sending; delete or soften anything you cannot point to.
- **Right message, wrong audience.** Symptom: a reply is addressed to the whole thread, or a shared channel, when part of it was meant for one person. Recovery: confirm recipients and channel against the original thread, and split private content into a separate message.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "confirm which bot picked up the task" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: task type.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Task confirmed in the app with evidence.
- [ ] Recipient, subject or channel, and every date and number in the outgoing text match the source thread exactly.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Nothing is sent in your name without a human reading the exact final text; drafts and labels are proposals, not actions.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — task type, audience of the surface, and data sensitivity — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents named Bots working from one persistent shared cloud computer, with approval prompts and a shared weekly usage pool. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

Convenience surfaces are the wrong place for credentials or private details.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
