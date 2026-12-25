---
name: martin-connection-register-keeping
description: Connection Register Keeping with Martin, the single-user executive-assistant style agent. Use when multiple email, calendar and Slack connections need a revocation map.
---

# Connection Register Keeping (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Multiple email, calendar and Slack connections need a revocation map.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Record each connection: service, account, scope, date, how to revoke
2. Note which features depend on each connection
3. Review the register monthly and revoke the unused
4. Keep the register outside Martin so exit is possible without it

## Guardrail
If you cannot list what is connected, you cannot leave safely.

## Evidence of done
Register complete enough for a stranger to revoke everything.

## Worked example

Scenario: three connected services where one was linked months ago for a single task and never reviewed since. The job is connection register keeping. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "connection register keeping", gathered before the request is sent
- Plus, stated up front: the current connection list, what each connection can read versus write, and which are still used weekly.

Request: "Connection register keeping. Constraints: the current connection list, what each connection can read versus write, and which are still used weekly. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Register complete enough for a stranger to revoke everything, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — if you cannot list what is connected, you cannot leave safely.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A connection granted for reading quietly carries write or send scope, so a summary task can change shared data.** Recovery: downgrade to the narrowest scope that still does the job, or disconnect and reconnect read-only.
- **Revoking access in the agent leaves the grant alive in the provider's own settings.** Recovery: revoke on both sides and confirm in the provider's security page that the grant is gone.
- **A new integration is connected to solve one task and then forgotten with broad scope.** Recovery: log it in your connection register with a review date the day it is connected.

## Verification checklist

- [ ] The evidence this skill promises actually exists: register complete enough for a stranger to revoke everything.
- [ ] The middle step was really done, not skipped: "review the register monthly and revoke the unused".
- [ ] The connection register matches the provider-side grants, one for one.
- [ ] Each remaining connection's scope is the narrowest that does its job.
- [ ] Revoked grants no longer appear in the provider's security settings.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Connect one account at a time, read-only first; write scope is earned by a named task, not granted by default.
- Passwords and one-time codes are never typed into chat to 'help' a connection along.
- Anything you stop using is disconnected, not merely ignored.
- Martin-specific boundary: contact texting/calling needs phone-number connection and iOS contact sync (no Android app was found), key background features are Pro-only, and continuity is NOT VERIFIED — secondary reporting says the founders pivoted in Jan 2026 while plans remained on sale, with no official status notice found. Keep your own copies of anything this skill produces so a pivot or shutdown cannot take it with it (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Martin capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.
