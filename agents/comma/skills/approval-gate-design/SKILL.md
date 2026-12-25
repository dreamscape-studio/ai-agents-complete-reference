---
name: comma-approval-gate-design
description: Approval Gate Design for Comma, centred on needs-review pauses before consequential steps.
---

# Approval Gate Design

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for deciding what Comma may do alone versus ask first. It exists because Comma work is organised around needs-review pauses before consequential steps, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around needs-review pauses before consequential steps; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a three-column gate: alone, ask, never. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: a gate so loose it never pauses, or so tight it always does.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Set this up as a persistent task: deciding what Comma may do alone versus ask first. One-sentence outcome, deadline Wednesday 13 October evening, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For deciding what Comma may do alone versus ask first, Comma works the skill in order: (1) Frame the task around needs-review pauses before consequential steps; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a three-column gate: alone, ask, never. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (deciding what Comma may do alone versus ask first), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **A gate so loose it never pauses, or so tight it always does — the named risk for approval gate design.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A vendor or model claim is taken at face value and the workflow is built on a capability that does not exist as described.** Recovery: Verify the decisive claim on the official source or a low-stakes test before building on it; mark the rest NOT VERIFIED.
- **The task record and the chat thread diverge, and two devices show two different truths.** Recovery: Keep intermediate state in the task only; chat carries pointers to it, not the state itself.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in approval gate design, that means 'deciding what Comma may do alone versus ask first' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Open the task record and match state, ceiling, and deadline against the brief you approved.
- [ ] Check the attached evidence at its source (link, diff, receipt), not the task's own summary of itself.
- [ ] Evidence for approval gate design is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for approval gate design were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in approval gate design was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.
- Cost per task type is reported during the first two weeks; vague metering is where surprise bills come from.
- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.
- Comma-specific, applied to approval gate design: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.

## Capability grounding

For approval gate design (deciding what Comma may do alone versus ask first), this skill rests on documented Comma capability: read-only-first connected access and approval gates: spending, sending in your name, booking, cancelling or widening access waits for your explicit yes (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
