---
name: pally-incident-response
description: Respond when Pally spends, sends or books wrongly. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Incident Response for Agent Errors

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Respond when Pally spends, sends or books wrongly. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Stop the task and revoke the relevant access first.
2. Preserve confirmations, messages, timestamps and amounts.
3. Contact the merchant or recipient directly about correction.
4. Change the standing rule before reconnecting anything.

## Message to send

```text
Please handle this: Respond when Pally spends, sends or books wrongly. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Web bookings and purchases are documented with confirmation for unapproved actions. Keep that gate explicit in every instruction: totals, fees, cancellation terms and evidence before any payment.

## Evidence of done

An incident note with root cause and a changed rule. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Diagnosing while the agent still has the access that caused the harm.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Priya asks Pally to handle respond when Pally spends, sends or books wrongly, supplying host details you control (OS, install path, current version), the change window on 2027-01-07, and a snapshot/backup taken before anything changes. The agent works read-only/draft-only first and returns the change applied in the named window with before/after state recorded, a verification result (health check, hash, log excerpt), and a rollback path that was actually identified. Mid-run, the step "Preserve confirmations, messages, timestamps and amounts" is where Priya checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with incident note with root cause and a changed rule, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The change works but a side effect appears later (a channel drops, a schedule stops, a bind address widens).** Recovery: compare after-state against the pre-change snapshot, roll back the specific setting, and re-verify each surface. Re-run only the affected part of respond when Pally spends, sends or books wrongly, not the whole task, and compare against the first result.
- **A command or config key from documentation does not exist in your installed release.** Recovery: stop, check the installed version's own docs/help, and mark the documented step NOT VERIFIED for your release instead of improvising. Note it in the run log beside incident note with root cause and a changed rule, with the date it was caught.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (incident note with root cause and a changed rule) before closing the run.
- **The backup/snapshot turns out to be incomplete or unrestorable when needed.** Recovery: test-restore into a scratch location, fix the scope, and only then proceed with the change. Record the correction against this skill's inputs (host details you control (OS, install path, current version), the change window on 2027-01-07, and a snapshot/backup taken before anything changes) so the next run starts clean.
- **Known limit bites: Diagnosing while the agent still has the access that caused the harm.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — incident note with root cause and a changed rule — checked against the source records, not the agent's summary.
- [ ] Before/after state is recorded and diffed; health checks pass on the surfaces you actually use.
- [ ] Rollback was identified (and ideally rehearsed), not merely assumed.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never expose the service beyond a trusted network without strong authentication, and never paste passwords, one-time codes or full credentials into chat (in this skill: host details you control (OS, install path, current version), the change window on 2027-01-07, and a snapshot/backup taken before anything changes).
- Widening tool/channel/host access needs a named reason and your explicit approval; least privilege is the default — applied here to respond when Pally spends, sends or books wrongly.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in respond when Pally spends, sends or books wrongly; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: the optional Cloud Mac (terminal and iMessage access through a Pally-operated Mac) and custom/MCP integration scoping (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
