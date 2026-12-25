---
name: comma-loop-design
description: Loop Design for Comma, centred on event-watching Loops.
---

# Loop Design

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for watching for a price, reply or status change without polling by hand. It exists because Comma work is organised around event-watching Loops, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around event-watching Loops; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a Loop spec with trigger, quiet rule and stop condition. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: a Loop that messages on every non-change and trains you to ignore it.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Watch this for me: watching for a price, reply or status change without polling by hand. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on the evening before 25 January or when I say stop. Quiet hours always apply."

**Run.** For watching for a price, reply or status change without polling by hand, Comma works the skill in order: (1) Frame the task around event-watching Loops; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a Loop spec with trigger, quiet rule and stop condition. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (watching for a price, reply or status change without polling by hand), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **A Loop that messages on every non-change and trains you to ignore it — the named risk for loop design.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **The brief names activities instead of an outcome, so the task can be 'busy' forever without ever being done.** Recovery: Rewrite the brief as outcome plus evidence of done; if evidence cannot be named, the task is not ready to delegate.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in loop design, that means 'watching for a price, reply or status change without polling by hand' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Evidence for loop design is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for loop design were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in loop design was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Comma-specific, applied to loop design: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.

## Capability grounding

For loop design (watching for a price, reply or status change without polling by hand), this skill rests on documented Comma capability: persistent tasks with in-progress, needs-review and done states, plus proactive briefings/routines and event-watching Loops (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
