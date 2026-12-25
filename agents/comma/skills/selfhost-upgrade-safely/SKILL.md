---
name: comma-selfhost-upgrade-safely
description: Upgrading a Self-Host Safely for Comma, centred on self-hosting with Docker Compose.
---

# Upgrading a Self-Host Safely

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for an upstream update to your self-hosted Comma. It exists because Comma work is organised around self-hosting with Docker Compose, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around self-hosting with Docker Compose; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce an upgrade runbook: snapshot, update, smoke test, rollback. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: upgrading production on a Friday with no snapshot.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Run this as a bounded task: an upstream update to your self-hosted Comma. Work on a branch/copy, show me the diff and test results before anything merges or deploys, and stop at needs-review by Thursday 04 March, before 21:00."

**Run.** For an upstream update to your self-hosted Comma, Comma works the skill in order: (1) Frame the task around self-hosting with Docker Compose; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce an upgrade runbook: snapshot, update, smoke test, rollback. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a diff or pull request link with test output, files changed, and what was explicitly not tested, tied to this job (an upstream update to your self-hosted Comma), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Upgrading production on a Friday with no snapshot — the named risk for upgrading a self-host safely.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **An automated fix touches files outside the agreed scope, and the diff quietly grows.** Recovery: Bound the task to named paths, review the full diff file list, and reject out-of-scope changes rather than cherry-picking silently.
- **The change works in the agent's environment but breaks on your machine or in production because versions or data differ.** Recovery: State which machine/environment ran it, pin versions, and re-run the same checks where it will actually live.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in upgrading a self-host safely, that means 'an upstream update to your self-hosted Comma' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm no secrets, customer data, or out-of-scope files appear in the final diff.
- [ ] Read the diff yourself and match files changed against the agreed scope.
- [ ] Evidence for upgrading a self-host safely is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for upgrading a self-host safely were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in upgrading a self-host safely was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Generated code carries its licence provenance; unknown-origin snippets are not merged.
- Secrets and keys never enter the repo, chat, or task text; use the platform's secret store and rotate anything exposed.
- Production credentials and customer data never enter a delegated coding task, even for debugging.
- Comma-specific, applied to upgrading a self-host safely: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.

## Capability grounding

For upgrading a self-host safely (an upstream update to your self-hosted Comma), this skill rests on documented Comma capability: self-hosting with Docker Compose so data stays in your own databases; Comma itself is documented as AGPL-3.0 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
