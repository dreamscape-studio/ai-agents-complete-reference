---
name: pally-automation-design
description: Design documented custom automations that stay quiet until they matter. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Custom Automation Design

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Design documented custom automations that stay quiet until they matter. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. State the trigger, the condition and the exact message you want.
2. Add a stop condition and an expiry date to every automation.
3. Test with one harmless trigger before trusting it.
4. Review active automations monthly and delete the forgotten ones.

## Message to send

```text
Please handle this: Design documented custom automations that stay quiet until they matter. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Pally is messaging-native: it lives in iMessage, RCS with SMS fallback, WhatsApp or Telegram, plus phone calls and email, with no ordinary Pally mobile app to install. Write instructions as short, complete messages, because the thread is the interface and the audit trail.

## Evidence of done

An automation list with triggers, stop conditions and expiries. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- An automation without an expiry becomes permanent noise.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Tom asks Pally to handle design documented custom automations that stay quiet until they matter, supplying host details you control (OS, install path, current version), the change window on 2027-04-13, and a snapshot/backup taken before anything changes. The agent works read-only/draft-only first and returns the change applied in the named window with before/after state recorded, a verification result (health check, hash, log excerpt), and a rollback path that was actually identified. Mid-run, the step "Add a stop condition and an expiry date to every automation" is where Tom checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with automation list with triggers, stop conditions and expiries, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The change works but a side effect appears later (a channel drops, a schedule stops, a bind address widens).** Recovery: compare after-state against the pre-change snapshot, roll back the specific setting, and re-verify each surface. Note it in the run log beside automation list with triggers, stop conditions and expiries, with the date it was caught.
- **A command or config key from documentation does not exist in your installed release.** Recovery: stop, check the installed version's own docs/help, and mark the documented step NOT VERIFIED for your release instead of improvising. Then re-check the promised evidence (automation list with triggers, stop conditions and expiries) before closing the run.
- **The backup/snapshot turns out to be incomplete or unrestorable when needed.** Recovery: test-restore into a scratch location, fix the scope, and only then proceed with the change. Record the correction against this skill's inputs (host details you control (OS, install path, current version), the change window on 2027-04-13, and a snapshot/backup taken before anything changes) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of design documented custom automations that stay quiet until they matter, not the whole task, and compare against the first result.
- **Known limit bites: An automation without an expiry becomes permanent noise.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — automation list with triggers, stop conditions and expiries — checked against the source records, not the agent's summary.
- [ ] Before/after state is recorded and diffed; health checks pass on the surfaces you actually use.
- [ ] Rollback was identified (and ideally rehearsed), not merely assumed.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never expose the service beyond a trusted network without strong authentication, and never paste passwords, one-time codes or full credentials into chat (in this skill: host details you control (OS, install path, current version), the change window on 2027-04-13, and a snapshot/backup taken before anything changes).
- Widening tool/channel/host access needs a named reason and your explicit approval; least privilege is the default — applied here to design documented custom automations that stay quiet until they matter.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in design documented custom automations that stay quiet until they matter; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: the optional Cloud Mac (terminal and iMessage access through a Pally-operated Mac) and custom/MCP integration scoping (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
