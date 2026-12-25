---
name: comma-read-only-first-access
description: Read-Only First Access for Comma, centred on read-only defaults for browser, files and computer use.
---

# Read-Only First Access

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for first week with a newly connected account or machine. It exists because Comma work is organised around read-only defaults for browser, files and computer use, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around read-only defaults for browser, files and computer use; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a staged access plan: read, draft, then narrow write. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: skipping straight to write because the demo looked smooth.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Audit this with me: first week with a newly connected account or machine. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by Wednesday 04 August, before 19:00. Change nothing until I say so."

**Run.** For first week with a newly connected account or machine, Comma works the skill in order: (1) Frame the task around read-only defaults for browser, files and computer use; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a staged access plan: read, draft, then narrow write. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (first week with a newly connected account or machine), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Skipping straight to write because the demo looked smooth — the named risk for read-only first access.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Deletion is assumed complete when only the app connection was removed, while retained data or backups persist.** Recovery: Separate disconnect, data deletion, and account deletion; request each explicitly and keep written confirmation with dates.
- **A connected account is the wrong one (personal vs work/family) and data lands in the wrong place.** Recovery: Name the exact account in the brief and verify the connected identity on the provider page before first use.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in read-only first access, that means 'first week with a newly connected account or machine' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm a revoked connection really fails on a low-stakes test, not just in the settings list.
- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] Evidence for read-only first access is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for read-only first access were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in read-only first access was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Provider app registrations made in your name are inventoried like accounts, with owners and revoke paths.
- Least privilege is the default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Comma-specific, applied to read-only first access: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.

## Capability grounding

For read-only first access (first week with a newly connected account or machine), this skill rests on documented Comma capability: read-only-first connected access and approval gates: spending, sending in your name, booking, cancelling or widening access waits for your explicit yes (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
