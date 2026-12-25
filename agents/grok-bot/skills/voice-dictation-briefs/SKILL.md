---
name: voice-dictation-briefs
description: Dictate a delegation brief that survives transcription errors.
---

# Voice dictation briefs

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Dictate a delegation brief that survives transcription errors. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Goal; constraints; numbers and names involved

## Procedure

1. Dictate in the order goal, constraints, approval gate, evidence
2. Spell names and read numbers digit by digit for amounts and dates
3. Ask the bot to repeat the brief back before starting
4. Correct the repeat, not the original hope

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Repeated-back brief you have confirmed. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

One concrete run, with invented data, of the job above — dictate a delegation brief that survives transcription errors:

- **Input:** goal, constraints, and numbers and names involved — concretely, a brief from Sara Lindqvist for Harbour Legal, needed Thursday 21 May, with one supplied logo file and no approved photography.
- **Run:** the run follows the steps above, beginning: dictate in the order goal, constraints, approval gate, evidence; the step that decides quality here is: spell names and read numbers digit by digit for amounts and dates.
- **Output:** the finished result of voice dictation briefs, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** nothing leaves this run until Sara Lindqvist has checked the output against the source material named under Input.

## Failure modes and recovery

- **Polished output, wrong facts.** Symptom: the artefact looks finished while a name, date, price, or claim inside it is wrong or invented. Recovery: proof the artefact as a document first — every word and number — before judging it as design.
- **Licence or likeness problem.** Symptom: generated or stock imagery carries unclear commercial rights, or a real person's likeness, into a public artefact. Recovery: record the source and licence of every asset, and keep unlicensed or likeness-bearing material out of anything public.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "ask the bot to repeat the brief back before starting" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: goal.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Repeated-back brief you have confirmed.
- [ ] The exported file opens outside the tool, at the size the real audience will see, with text legible and nothing cropped.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Nothing is published, posted, or sent to the audience from inside this skill; a named human approves the exact artefact and its audience first.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — goal, constraints, and numbers and names involved — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents voice dictation and live voice chat as documented input surfaces. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

A misheard amount or date becomes a real instruction.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
