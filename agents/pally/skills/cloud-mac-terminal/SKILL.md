---
name: pally-cloud-mac-terminal
description: Bound terminal work on the optional Cloud Mac. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Cloud Mac Terminal Tasks

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Bound terminal work on the optional Cloud Mac. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Define the working directory and the commands in scope.
2. Forbid credential access and destructive commands by standing rule.
3. Require command output, not a summary, for anything that changes files.
4. Review the first sessions line by line before loosening bounds.

## Message to send

```text
Please handle this: Bound terminal work on the optional Cloud Mac. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Trusted Pals coordination with other users' Pally assistants is documented. Coordination shares plans across people, so agree what may be shared before the assistants start negotiating on your behalf.

## Evidence of done

Command output you can inspect for every change. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Terminal access is the deepest access you can grant; treat summaries as insufficient.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Tom asks Pally to handle bound terminal work on the optional Cloud Mac, supplying host details you control (OS, install path, current version), the change window on 2027-04-01, and a snapshot/backup taken before anything changes. The agent works read-only/draft-only first and returns the change applied in the named window with before/after state recorded, a verification result (health check, hash, log excerpt), and a rollback path that was actually identified. Mid-run, the step "Forbid credential access and destructive commands by standing rule" is where Tom checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with command output you can inspect for every change, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The change works but a side effect appears later (a channel drops, a schedule stops, a bind address widens).** Recovery: compare after-state against the pre-change snapshot, roll back the specific setting, and re-verify each surface. Note it in the run log beside command output you can inspect for every change, with the date it was caught.
- **A command or config key from documentation does not exist in your installed release.** Recovery: stop, check the installed version's own docs/help, and mark the documented step NOT VERIFIED for your release instead of improvising. Then re-check the promised evidence (command output you can inspect for every change) before closing the run.
- **The backup/snapshot turns out to be incomplete or unrestorable when needed.** Recovery: test-restore into a scratch location, fix the scope, and only then proceed with the change. Record the correction against this skill's inputs (host details you control (OS, install path, current version), the change window on 2027-04-01, and a snapshot/backup taken before anything changes) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of bound terminal work on the optional Cloud Mac, not the whole task, and compare against the first result.
- **Known limit bites: Terminal access is the deepest access you can grant; treat summaries as insufficient.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — command output you can inspect for every change — checked against the source records, not the agent's summary.
- [ ] Before/after state is recorded and diffed; health checks pass on the surfaces you actually use.
- [ ] Rollback was identified (and ideally rehearsed), not merely assumed.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never expose the service beyond a trusted network without strong authentication, and never paste passwords, one-time codes or full credentials into chat (in this skill: host details you control (OS, install path, current version), the change window on 2027-04-01, and a snapshot/backup taken before anything changes).
- Widening tool/channel/host access needs a named reason and your explicit approval; least privilege is the default — applied here to bound terminal work on the optional Cloud Mac.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in bound terminal work on the optional Cloud Mac; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: the optional Cloud Mac (terminal and iMessage access through a Pally-operated Mac) and custom/MCP integration scoping (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
