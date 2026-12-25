---
name: presentation-drafting
description: Draft slides from an outline you approve first.
---

# Presentation drafting Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Draft slides from an outline you approve first. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Audience; message; source material; slide limit

## Procedure

1. Approve the outline before any slides
2. One claim per slide with its source
3. Keep speaker notes separate from slide text
4. Check every chart number against its source

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Deck draft with sourced claims. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

Invented example, using this skill exactly as written — draft slides from an outline you approve first:

- **Input:** audience, message, source material, and slide limit — concretely, a brief from Marcus Webb for Kite & Co, needed Friday 12 June, with one supplied logo file and no approved photography.
- **Run:** the run follows the steps above, beginning: approve the outline before any slides; the step that decides quality here is: check every chart number against its source.
- **Output:** the finished result of presentation drafting bot, covering the case above, with Marcus Webb named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until Marcus Webb has checked the output against the source material named under Input.

## Failure modes and recovery

- **Polished output, wrong facts.** Symptom: the artefact looks finished while a name, date, price, or claim inside it is wrong or invented. Recovery: proof the artefact as a document first — every word and number — before judging it as design.
- **Licence or likeness problem.** Symptom: generated or stock imagery carries unclear commercial rights, or a real person's likeness, into a public artefact. Recovery: record the source and licence of every asset, and keep unlicensed or likeness-bearing material out of anything public.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "keep speaker notes separate from slide text" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: audience.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Deck draft with sourced claims.
- [ ] The exported file opens outside the tool, at the size the real audience will see, with text legible and nothing cropped.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Nothing is published, posted, or sent to the audience from inside this skill; a named human approves the exact artefact and its audience first.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — audience, message, and source material — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents named Bots working from one persistent shared cloud computer, with approval prompts and a shared weekly usage pool. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

Polished slides make weak numbers look settled.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
