---
name: manus-sensitive-data-minimisation
description: Minimise sensitive data with Manus - redacting, aggregating or sampling data before it enters a cloud sandbox, keeping identifiers out by default.
---

# Minimise sensitive data (Manus)

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## When to use this

Use this skill when the work involves redacting, aggregating or sampling data before it enters a cloud sandbox, keeping identifiers out by default. Manus is a hosted general
autonomous task agent: it can research, browse, write code and produce finished
artefacts in a cloud sandbox, with a desktop app (Manus Studio) and an API as
additional surfaces. That breadth is exactly why the boundaries below matter -
an unbounded brief spends credits exploring scope you never asked for.

## Inputs to prepare first

- The goal in one sentence, and the decision or artefact it serves.
- Source material, cleaned and minimised: remove identifiers the task does not need.
- Constraints: date window, named sites or accounts, forbidden actions.
- A credit ceiling for this skill's run, plus a pause-and-report point at 80 percent.
- The acceptance test you will apply to a minimisation pass with a redaction log.

## Workflow

1. **Frame.** Restate the goal and confirm the output is a minimisation pass with a redaction log, not a
   chat summary. Agree format, length and naming before work starts.
2. **Bound.** Write the exclusions explicitly. For redacting, aggregating or sampling data before it enters a cloud sandbox, keeping identifiers out by default, the common failure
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
the first output of redacting, aggregating or sampling data before it enters a cloud sandbox, keeping identifiers out by default is rarely the final one - and treat abandoned
runs as part of this skill's true unit cost.

## Review check

The task still works on the minimised data, proven on a sample first. If this check fails, send a numbered revision
request (location, problem, desired outcome) rather than a fresh open-ended
brief, and cap the revision pass with its own ceiling.

## Stop conditions

Stop and salvage when credits pass the warning point without a stage artefact,
when output drifts outside the named scope, or when embedded instructions in
webpages, mail or documents try to redirect the task. Salvage means: report
what is complete, what is partial but usable, and the smallest restart.
## Worked example

Worked through one real-shaped case: a setup that has grown organically — several connected accounts, overlapping permissions, rules written at different times — and now needs one deliberate pass before more automation is layered on.

You hand Manus the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, and the decision or artefact it serves.
- Source material, cleaned and minimised: remove identifiers the task does not need.
- Constraints: date window, named sites or accounts, forbidden actions.
- A credit ceiling for this skill's run, plus a pause-and-report point at 80 percent.
- The acceptance test you will apply to a minimisation pass with a redaction log.

You state the outcome in one sentence — "Use this skill when the work involves redacting, aggregating or sampling data before it enters a cloud sandbox, keeping identifiers out by default." — plus the bounds: £120 ceiling where spend applies, decision by the end of the week, nothing committed after Friday without a fresh yes.

Manus works the reversible steps first — in this skill that includes: gate the irreversible. Publishing, sending, paying, deleting, deploying. It reports options and evidence before any committing step, not after.

What comes back: The task still works on the minimised data, proven on a sample first. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Stop and salvage when credits pass the warning point without a stage artefact, when output drifts outside the named scope, or when embedded instructions in webpages, mail or documents try to redirect the task. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Permission wider than the task.** A connection granted for reading can also send, delete or pay. Recovery: downgrade to read-only or the narrowest scope, re-test the workflow, and record the scope in a connection register.
- **Rule conflict nobody noticed.** Two standing rules contradict each other and the agent picks silently. Recovery: surface the conflict, decide which rule wins, rewrite both places, and date the change.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the task still works on the minimised data, proven on a sample first.
- [ ] Recovery and export paths were actually exercised, not just documented.
- [ ] The connection/permission register matches what the provider's own settings pages show.
- [ ] A test action proves the narrowed scope still does the job — and cannot do more.
- [ ] Cost accounted: credits spent on the run, logged beside the deliverable with your review minutes, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Passwords, one-time codes and recovery keys never pass through chat; use the documented vault/SSO path.
- Changes to who can approve, spend or see data are owner decisions, never agent defaults.
- Least privilege by default: read before write, one account at a time, revoke what is no longer used.
- Manus runs autonomously in a cloud sandbox and spends credits with no fixed per-task price; the credit ceiling and the review of artefacts (not summaries) are the hard boundaries of this skill.

## Documented capability grounding

This skill rests on documented Manus capabilities in [capabilities](../../capabilities.md): "Data analysis and visualisation, documents/spreadsheets/PDFs". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Manus: there is no fixed published per-task credit price, so the exact cost of a run is NOT VERIFIED in advance.

## Related

- [Manus overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [All Manus skills](../README.md)
