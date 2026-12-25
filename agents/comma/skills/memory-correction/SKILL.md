---
name: comma-memory-correction
description: Memory Correction for Comma, centred on continuing memory across devices.
---

# Memory Correction

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for preferences remembered wrongly and repeated everywhere. It exists because Comma work is organised around continuing memory across devices, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around continuing memory across devices; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a correction session listing memory claims for you to strike. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: correcting one chat while the stored preference stays wrong.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Set this up carefully: preferences remembered wrongly and repeated everywhere. Show me exactly what will be remembered, who or what can reference it, and how I erase it, before we rely on it. Review together on Wednesday 15 September evening."

**Run.** For preferences remembered wrongly and repeated everywhere, Comma works the skill in order: (1) Frame the task around continuing memory across devices; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a correction session listing memory claims for you to strike. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a readable memory entry (or character/world definition) you can edit or erase, with its sharing setting visible, tied to this job (preferences remembered wrongly and repeated everywhere), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Correcting one chat while the stored preference stays wrong — the named risk for memory correction.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A shared/published item exposes more than intended because its visibility setting was never checked.** Recovery: Check private-versus-published before sharing any link, and re-check after edits; public listings may go through safety checks but visibility is your control.
- **A wrong or outdated fact is remembered and then confidently resurfaced in later conversations.** Recovery: Correct memory explicitly ('remember X, forget Y'), audit monthly, and treat remembered claims as checkable, not true.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in memory correction, that means 'preferences remembered wrongly and repeated everywhere' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm sharing settings on anything published, after the last edit, not before it.
- [ ] Ask what is remembered about the topic and compare it line by line with what you intended.
- [ ] Evidence for memory correction is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for memory correction were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in memory correction was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Story/character content stays clearly fictional and never impersonates a real person.
- Characters are AI versions, not real people; character/roleplay features are adults-only where documented and never a substitute for human support.
- Other people's private details are not stored as memory facts about them without a need and a basis.
- Comma-specific, applied to memory correction: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.

## Capability grounding

For memory correction (preferences remembered wrongly and repeated everywhere), this skill rests on documented Comma capability: read-only-first connected access and approval gates: spending, sending in your name, booking, cancelling or widening access waits for your explicit yes (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
