---
name: doti-support-escalation-continuity-routine
description: "Support Escalation: Continuity Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Support Escalation: Continuity Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for continuity routine work centred on support escalation. Documented basis: support is reachable at the documented support address. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Timestamps and exact instruction texts
- Evidence collected before contacting support
- Secrets that must never enter a support thread
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Collect timestamps and screenshots first
2. Describe expected versus actual behaviour
3. Keep the reply with your account records

## Guardrails specific to this skill
- Design against: Debugging by re-issuing the failing instruction repeatedly.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Account changes via support follow official channels only. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Support thread with resolution recorded. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Debugging by re-issuing the failing instruction repeatedly.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Watch this for me: continuity routine work centred on support escalation. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Sunday 06 June, before 20:00 or when I say stop. Quiet hours always apply."

**Run.** For continuity routine work centred on support escalation, Doti works the skill in order: (1) Collect timestamps and screenshots first; (2) Describe expected versus actual behaviour; (3) Keep the reply with your account records. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (continuity routine work centred on support escalation), plus a plain statement of anything still open. That matches this skill's evidence bar: Support thread with resolution recorded. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **Debugging by re-issuing the failing instruction repeatedly — the named risk for support escalation: continuity routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The threshold is set on the wrong unit or baseline, so real changes never cross it and noise does.** Recovery: Restate threshold with unit, baseline, and one example that should and should not alert; test both.
- **Duplicate alerts for one change arrive on two channels and contradictory actions follow.** Recovery: One alerting channel per watch; other channels get the digest, and every alert carries the observed timestamp.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in support escalation: continuity routine, that means 'continuity routine work centred on support escalation' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Evidence for support escalation: continuity routine is present and checked at the source: Support thread with resolution recorded.
- [ ] Inputs for support escalation: continuity routine were confirmed before starting, in particular: Secrets that must never enter a support thread.
- [ ] The approval gate held: nothing in support escalation: continuity routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Doti-specific, applied to support escalation: continuity routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.

## Capability grounding

For support escalation: continuity routine (continuity routine work centred on support escalation), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
