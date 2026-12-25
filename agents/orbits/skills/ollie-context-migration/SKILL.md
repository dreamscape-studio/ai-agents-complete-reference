---
name: ollie-context-migration
description: "Ollie Context Migration skill."
---

# Ollie Context Migration — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for migrating household context from Ollie into Orbits. Documented basis: Ollie context import. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

Ollie export or routines, preferences, members. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Paste into personal Bit chat** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Review saved details in What Bit knows** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Recreate events and lists manually** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Reconnect accounts deliberately** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

context carried over without false completeness. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Import does not recreate reminders, events, lists or connections; ZIP archives are excluded. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, save the household routines from this pasted context to private memory and list what you saved for review.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Karim asks Orbits (Bit) to handle migrating household context from Ollie into Orbits, supplying Ollie export or routines, preferences, members. Concretely that means host details you control (OS, install path, current version), the change window on 2027-06-12, and a snapshot/backup taken before anything changes. The agent works read-only/draft-only first and returns the change applied in the named window with before/after state recorded, a verification result (health check, hash, log excerpt), and a rollback path that was actually identified. Mid-run, the step "Review saved details in What Bit knows — do this in Orbits/Bit and confirm the result in the app before moving on" is where Karim checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with context carried over without false completeness, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The change works but a side effect appears later (a channel drops, a schedule stops, a bind address widens).** Recovery: compare after-state against the pre-change snapshot, roll back the specific setting, and re-verify each surface. Record the correction against this skill's inputs (Ollie export or routines, preferences, members) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of migrating household context from Ollie into Orbits, not the whole task, and compare against the first result.
- **A command or config key from documentation does not exist in your installed release.** Recovery: stop, check the installed version's own docs/help, and mark the documented step NOT VERIFIED for your release instead of improvising. Note it in the run log beside context carried over without false completeness, with the date it was caught.
- **The backup/snapshot turns out to be incomplete or unrestorable when needed.** Recovery: test-restore into a scratch location, fix the scope, and only then proceed with the change. Then re-check the promised evidence (context carried over without false completeness) before closing the run.
- **Known limit bites: Import does not recreate reminders, events, lists or connections; ZIP archives are excluded.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — context carried over without false completeness — checked against the source records, not the agent's summary.
- [ ] Before/after state is recorded and diffed; health checks pass on the surfaces you actually use.
- [ ] Rollback was identified (and ideally rehearsed), not merely assumed.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never expose the service beyond a trusted network without strong authentication, and never paste passwords, one-time codes or full credentials into chat (in this skill: Ollie export or routines, preferences, members).
- Widening tool/channel/host access needs a named reason and your explicit approval; least privilege is the default — applied here to migrating household context from Ollie into Orbits.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in migrating household context from Ollie into Orbits; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: the Orbits app surfaces (Today screen, widgets, Home/You) rather than any self-hosted component (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
