---
name: manus-slide-deck-from-data
description: Build a slide deck from raw data with Manus - turning analysis into a deck where each slide carries one claim, its evidence and its caveat, in that order.
---

# Build a slide deck from raw data (Manus)

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## When to use this

Use this skill when the work involves turning analysis into a deck where each slide carries one claim, its evidence and its caveat, in that order. Manus is a hosted general
autonomous task agent: it can research, browse, write code and produce finished
artefacts in a cloud sandbox, with a desktop app (Manus Studio) and an API as
additional surfaces. That breadth is exactly why the boundaries below matter -
an unbounded brief spends credits exploring scope you never asked for.

## Inputs to prepare first

- The goal in one sentence, and the decision or artefact it serves.
- Source material, cleaned and minimised: remove identifiers the task does not need.
- Constraints: date window, named sites or accounts, forbidden actions.
- A credit ceiling for this skill's run, plus a pause-and-report point at 80 percent.
- The acceptance test you will apply to a deck plus a speaker-notes file citing the source behind each slide.

## Workflow

1. **Frame.** Restate the goal and confirm the output is a deck plus a speaker-notes file citing the source behind each slide, not a
   chat summary. Agree format, length and naming before work starts.
2. **Bound.** Write the exclusions explicitly. For turning analysis into a deck where each slide carries one claim, its evidence and its caveat, in that order, the common failure
   is scope drift: adjacent questions, extra polish and unrequested formats all
   burn credits and review time.
3. **Stage.** Split the run so each stage ends in an artefact you can inspect.
   Inspect stage outputs before authorising the next stage; do not let a long
   run compound an early misunderstanding.
4. **Gate the irreversible.** Publishing, sending, paying, deleting, deploying
   or contacting people waits for your explicit approval, every time.
5. **Review against evidence.** Apply the check below to the artefact itself,
   not to Manus's summary of it.
6. **Record.** Log credits spent, human review minutes and the verdict, so the
   next run of this skill starts from measured costs.

## Credit control

Estimate before starting, using your own observed rates from past runs; no
fixed published per-task price exists to lean on. Keep a revision reserve -
the first output of turning analysis into a deck where each slide carries one claim, its evidence and its caveat, in that order is rarely the final one - and treat abandoned
runs as part of this skill's true unit cost.

## Review check

Removing any slide's chart would not change its headline claim, or the claim is softened. If this check fails, send a numbered revision
request (location, problem, desired outcome) rather than a fresh open-ended
brief, and cap the revision pass with its own ceiling.

## Stop conditions

Stop and salvage when credits pass the warning point without a stage artefact,
when output drifts outside the named scope, or when embedded instructions in
webpages, mail or documents try to redirect the task. Salvage means: report
what is complete, what is partial but usable, and the smallest restart.
## Worked example

Take a concrete case — a client-facing deliverable with a fixed deadline, an existing house style it must match, and two sections whose facts only the owner can confirm.

You hand Manus the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, and the decision or artefact it serves.
- Source material, cleaned and minimised: remove identifiers the task does not need.
- Constraints: date window, named sites or accounts, forbidden actions.
- A credit ceiling for this skill's run, plus a pause-and-report point at 80 percent.
- The acceptance test you will apply to a deck plus a speaker-notes file citing the source behind each slide.

The ask, stated plainly: "Use this skill when the work involves turning analysis into a deck where each slide carries one claim, its evidence and its caveat, in that order." — with a ceiling of $150 where money is involved, a decision needed within 48 hours, and Saturday as the hard deadline.

Manus works the reversible steps first — in this skill that includes: gate the irreversible. Publishing, sending, paying, deleting, deploying. It reports options and evidence before any committing step, not after.

What comes back: Removing any slide's chart would not change its headline claim, or the claim is softened. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Stop and salvage when credits pass the warning point without a stage artefact, when output drifts outside the named scope, or when embedded instructions in webpages, mail or documents try to redirect the task. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Style and brand drift.** Fonts, tone or claims wander from the approved identity. Recovery: diff against the brand/style reference, correct the drift in one numbered revision pass, and pin the reference into the brief.
- **Rights problem in generated media.** An image, voice or music element has unclear licence for the intended use. Recovery: replace it with a licensed or original asset and record provenance for everything that ships.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: removing any slide's chart would not change its headline claim, or the claim is softened.
- [ ] The artefact matches the agreed format, length and style reference.
- [ ] Licences/provenance for media elements are recorded with the deliverable.
- [ ] Facts, numbers and names in the final artefact match their sources.
- [ ] Cost accounted: credits spent on the run, logged beside the deliverable with your review minutes, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Real people's likeness, voice or words are used only with their consent and within the agreed scope.
- Confidential source material pasted into the task is minimised; client data never becomes training fodder by default — check the documented data terms.
- Nothing is published or sent to clients/audiences without approval of the final artefact itself.
- Manus runs autonomously in a cloud sandbox and spends credits with no fixed per-task price; the credit ceiling and the review of artefacts (not summaries) are the hard boundaries of this skill.

## Documented capability grounding

This skill rests on documented Manus capabilities in [capabilities](../../capabilities.md): "Build web apps, mobile apps and games; Figma-to-code; app publishing/test builds". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Manus: there is no fixed published per-task credit price, so the exact cost of a run is NOT VERIFIED in advance.

## Related

- [Manus overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [All Manus skills](../README.md)
