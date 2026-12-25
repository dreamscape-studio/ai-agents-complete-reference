---
name: comma-x-monitoring-loop
description: X Monitoring Loop for Comma, centred on X integration with Loops.
---

# X Monitoring Loop

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for watching mentions for a launch without living on X. It exists because Comma work is organised around X integration with Loops, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around X integration with Loops; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a Loop that reports only posts needing a reply, with drafts. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: engaging publicly in your name on autopilot.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Watch this for me: watching mentions for a launch without living on X. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Saturday 17 April at 10:45 or when I say stop. Quiet hours always apply."

**Run.** For watching mentions for a launch without living on X, Comma works the skill in order: (1) Frame the task around X integration with Loops; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a Loop that reports only posts needing a reply, with drafts. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (watching mentions for a launch without living on X), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Engaging publicly in your name on autopilot — the named risk for x monitoring loop.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The threshold is set on the wrong unit or baseline, so real changes never cross it and noise does.** Recovery: Restate threshold with unit, baseline, and one example that should and should not alert; test both.
- **Duplicate alerts for one change arrive on two channels and contradictory actions follow.** Recovery: One alerting channel per watch; other channels get the digest, and every alert carries the observed timestamp.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in x monitoring loop, that means 'watching mentions for a launch without living on X' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Evidence for x monitoring loop is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for x monitoring loop were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in x monitoring loop was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Comma-specific, applied to x monitoring loop: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.

## Capability grounding

For x monitoring loop (watching mentions for a launch without living on X), this skill rests on documented Comma capability: connected integrations (mail, calendar, Drive, chat channels) used inside persistent tasks with needs-review pauses (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
