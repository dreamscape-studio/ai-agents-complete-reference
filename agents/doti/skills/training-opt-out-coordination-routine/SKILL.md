---
name: doti-training-opt-out-coordination-routine
description: "Training Opt-Out: Coordination Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Training Opt-Out: Coordination Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for coordination routine work centred on training opt-out. Documented basis: eligible interactions may train models unless you opt out; Google data is excluded. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Your training preference
- Date you opted out
- Data types you will never send regardless
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Opt out early if that is your preference and note the date
2. Confirm the setting in the dashboard
3. Keep secrets out of texts either way

## Guardrails specific to this skill
- Design against: Assuming opt-out covers data already sent.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Sharing sensitive data is your decision per item, never a default. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Opt-out confirmation with date recorded. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Assuming opt-out covers data already sent.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Audit this with me: coordination routine work centred on training opt-out. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by the evening before 21 October. Change nothing until I say so."

**Run.** For coordination routine work centred on training opt-out, Doti works the skill in order: (1) Opt out early if that is your preference and note the date; (2) Confirm the setting in the dashboard; (3) Keep secrets out of texts either way. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (coordination routine work centred on training opt-out), plus a plain statement of anything still open. That matches this skill's evidence bar: Opt-out confirmation with date recorded. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **Assuming opt-out covers data already sent — the named risk for training opt-out: coordination routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Scope creep: a connection granted for one task quietly holds write access to mail, files, or calendar it never needed.** Recovery: Review scopes against the task that justified them; downgrade to read-only or revoke, then re-test the task still works.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in training opt-out: coordination routine, that means 'coordination routine work centred on training opt-out' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm a revoked connection really fails on a low-stakes test, not just in the settings list.
- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] Evidence for training opt-out: coordination routine is present and checked at the source: Opt-out confirmation with date recorded.
- [ ] Inputs for training opt-out: coordination routine were confirmed before starting, in particular: Your training preference.
- [ ] The approval gate held: nothing in training opt-out: coordination routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Provider app registrations made in your name are inventoried like accounts, with owners and revoke paths.
- Doti-specific, applied to training opt-out: coordination routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.

## Capability grounding

For training opt-out: coordination routine (coordination routine work centred on training opt-out), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
