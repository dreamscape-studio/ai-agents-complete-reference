---
name: comma-enterprise-selfhost-evaluation
description: Enterprise Self-Host Evaluation for Comma, centred on Enterprise custom including self-hosted company option.
---

# Enterprise Self-Host Evaluation

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for a company weighing hosted versus self-hosted Comma. It exists because Comma work is organised around Enterprise custom including self-hosted company option, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around Enterprise custom including self-hosted company option; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce an evaluation matrix: data, ops burden, AGPL, support unknowns. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: comparing licence cost only and ignoring operations.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Run this as a bounded task: a company weighing hosted versus self-hosted Comma. Work on a branch/copy, show me the diff and test results before anything merges or deploys, and stop at needs-review by Wednesday 24 March at 10:45."

**Run.** For a company weighing hosted versus self-hosted Comma, Comma works the skill in order: (1) Frame the task around Enterprise custom including self-hosted company option; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce an evaluation matrix: data, ops burden, AGPL, support unknowns. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a diff or pull request link with test output, files changed, and what was explicitly not tested, tied to this job (a company weighing hosted versus self-hosted Comma), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Comparing licence cost only and ignoring operations — the named risk for enterprise self-host evaluation.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A licence obligation (for example AGPL network-use terms) is missed because the code was treated as 'just open source'.** Recovery: Record the licence of every component touched and check obligations before modifying, hosting, or redistributing.
- **An automated fix touches files outside the agreed scope, and the diff quietly grows.** Recovery: Bound the task to named paths, review the full diff file list, and reject out-of-scope changes rather than cherry-picking silently.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in enterprise self-host evaluation, that means 'a company weighing hosted versus self-hosted Comma' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Re-run or inspect test output from the target environment, and note what remains NOT TESTED.
- [ ] Confirm no secrets, customer data, or out-of-scope files appear in the final diff.
- [ ] Evidence for enterprise self-host evaluation is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for enterprise self-host evaluation were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in enterprise self-host evaluation was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Generated code carries its licence provenance; unknown-origin snippets are not merged.
- Secrets and keys never enter the repo, chat, or task text; use the platform's secret store and rotate anything exposed.
- Production credentials and customer data never enter a delegated coding task, even for debugging.
- Comma-specific, applied to enterprise self-host evaluation: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.

## Capability grounding

For enterprise self-host evaluation (a company weighing hosted versus self-hosted Comma), this skill rests on documented Comma capability: self-hosting with Docker Compose so data stays in your own databases; Comma itself is documented as AGPL-3.0 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
