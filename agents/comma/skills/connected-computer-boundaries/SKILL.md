---
name: comma-connected-computer-boundaries
description: Connected Mac and Linux Boundaries for Comma, centred on connected-computer use, read-only until you allow more.
---

# Connected Mac and Linux Boundaries

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for letting Comma inspect a project folder on your own machine. It exists because Comma work is organised around connected-computer use, read-only until you allow more, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around connected-computer use, read-only until you allow more; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a read-only scope note with named folders and a widening rule. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: granting whole-disk write access for a one-folder job.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Audit this with me: letting Comma inspect a project folder on your own machine. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by Saturday 15 May at 11:45. Change nothing until I say so."

**Run.** For letting Comma inspect a project folder on your own machine, Comma works the skill in order: (1) Frame the task around connected-computer use, read-only until you allow more; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a read-only scope note with named folders and a widening rule. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (letting Comma inspect a project folder on your own machine), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Granting whole-disk write access for a one-folder job — the named risk for connected mac and linux boundaries.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Revoking access breaks a routine that depended on it, and the failure is silent until a deadline is missed.** Recovery: Before revoking, list dependent routines; after revoking, run one low-stakes test and watch for the expected report.
- **Deletion is assumed complete when only the app connection was removed, while retained data or backups persist.** Recovery: Separate disconnect, data deletion, and account deletion; request each explicitly and keep written confirmation with dates.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in connected mac and linux boundaries, that means 'letting Comma inspect a project folder on your own machine' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm a revoked connection really fails on a low-stakes test, not just in the settings list.
- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] Evidence for connected mac and linux boundaries is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for connected mac and linux boundaries were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in connected mac and linux boundaries was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Least privilege is the default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Exit readiness: keep your own register of connections and copies of confirmations so you can leave or survive a shutdown.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Comma-specific, applied to connected mac and linux boundaries: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.

## Capability grounding

For connected mac and linux boundaries (letting Comma inspect a project folder on your own machine), this skill rests on documented Comma capability: a cloud computer per workspace that keeps working when your Mac is closed, and browser/files/connected-computer use that is read-only until you allow more (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
