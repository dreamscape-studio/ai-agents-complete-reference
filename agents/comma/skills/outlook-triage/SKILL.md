---
name: comma-outlook-triage
description: Outlook Triage for Comma, centred on Microsoft Outlook integration.
---

# Outlook Triage

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for work mail kept separate from personal Gmail. It exists because Comma work is organised around Microsoft Outlook integration, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around Microsoft Outlook integration; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a work-only triage rule with its own approval gate. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: mixing work and personal context in one task.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Work this inbox/thread for me: work mail kept separate from personal Gmail. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by Sunday 18 April evening."

**Run.** For work mail kept separate from personal Gmail, Comma works the skill in order: (1) Frame the task around Microsoft Outlook integration; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a work-only triage rule with its own approval gate. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (work mail kept separate from personal Gmail), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Mixing work and personal context in one task — the named risk for outlook triage.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A draft answers an older message in the thread, not the latest one.** Recovery: Quote the exact message being answered in the decision list and re-check thread state before sending.
- **A vendor or model claim is taken at face value and the workflow is built on a capability that does not exist as described.** Recovery: Verify the decisive claim on the official source or a low-stakes test before building on it; mark the rest NOT VERIFIED.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in outlook triage, that means 'work mail kept separate from personal Gmail' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm no thread was archived, muted, or labelled beyond the rules you approved.
- [ ] Compare each approved draft with what actually sits in sent items, word for word.
- [ ] Evidence for outlook triage is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for outlook triage were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in outlook triage was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Do not widen mailbox/channel access to solve one thread; narrowest scope, read-only first where offered.
- Group threads are treated as public to the group; nothing private is drafted into them.
- Comma-specific, applied to outlook triage: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.

## Capability grounding

For outlook triage (work mail kept separate from personal Gmail), this skill rests on documented Comma capability: connected integrations (mail, calendar, Drive, chat channels) used inside persistent tasks with needs-review pauses (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
