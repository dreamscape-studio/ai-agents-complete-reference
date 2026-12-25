---
name: comma-watch-quick-capture
description: Watch Quick Capture for Comma, centred on Apple Watch surface (watchOS 11+ documented).
---

# Watch Quick Capture

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for capturing a task idea in ten seconds on the watch. It exists because Comma work is organised around Apple Watch surface (watchOS 11+ documented), so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around Apple Watch surface (watchOS 11+ documented); name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a capture phrase pattern that survives later triage. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: voice captures so terse they are meaningless by evening.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Research this for me: capturing a task idea in ten seconds on the watch. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by Wednesday 03 March evening; buy/book nothing."

**Run.** For capturing a task idea in ten seconds on the watch, Comma works the skill in order: (1) Frame the task around Apple Watch surface (watchOS 11+ documented); name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a capture phrase pattern that survives later triage. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (capturing a task idea in ten seconds on the watch), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Voice captures so terse they are meaningless by evening — the named risk for watch quick capture.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Fine print (renewal, eligibility, exclusions) contradicts the headline claim and is only found after committing.** Recovery: Read the terms section that governs money and cancellation before any yes; quote the clause, not a paraphrase.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in watch quick capture, that means 'capturing a task idea in ten seconds on the watch' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Check every NOT VERIFIED flag is either resolved from an official source or accepted knowingly.
- [ ] Confirm at least one source is the maker/provider itself, not only reviews or listings.
- [ ] Evidence for watch quick capture is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for watch quick capture were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in watch quick capture was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Comparison criteria are written before results arrive, so the shortlist cannot quietly redefine 'best'.
- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.
- Sponsored or affiliate content is labelled as such and never counted as independent evidence.
- Comma-specific, applied to watch quick capture: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For watch quick capture (capturing a task idea in ten seconds on the watch), this skill rests on documented Comma capability: a cloud computer per workspace that keeps working when your Mac is closed, and browser/files/connected-computer use that is read-only until you allow more (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
