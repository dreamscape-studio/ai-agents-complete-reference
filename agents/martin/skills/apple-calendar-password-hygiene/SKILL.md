---
name: martin-apple-calendar-password-hygiene
description: Apple Calendar Connection Hygiene with Martin, the single-user executive-assistant style agent. Use when apple/iCloud Calendar is documented to connect with an app-specific password.
---

# Apple Calendar Connection Hygiene (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Apple/iCloud Calendar is documented to connect with an app-specific password.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Generate the app-specific password in your Apple account, never reuse your main password
2. Record when it was created and how to revoke it
3. Rotate it if you change devices or suspect misuse
4. Disconnect calendars you no longer read

## Guardrail
An app-specific password is still a credential; it never goes in a chat message.

## Evidence of done
Connection register entry with creation date and revocation path.

## Worked example

Scenario: three connected services where one was linked months ago for a single task and never reviewed since. The job is apple calendar connection hygiene. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "apple calendar connection hygiene", gathered before the request is sent
- Plus, stated up front: the current connection list, what each connection can read versus write, and which are still used weekly.

Request: "Apple calendar connection hygiene. Constraints: the current connection list, what each connection can read versus write, and which are still used weekly. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Connection register entry with creation date and revocation path, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — an app-specific password is still a credential; it never goes in a chat message.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A connection granted for reading quietly carries write or send scope, so a summary task can change shared data.** Recovery: downgrade to the narrowest scope that still does the job, or disconnect and reconnect read-only.
- **Revoking access in the agent leaves the grant alive in the provider's own settings.** Recovery: revoke on both sides and confirm in the provider's security page that the grant is gone.
- **A new integration is connected to solve one task and then forgotten with broad scope.** Recovery: log it in your connection register with a review date the day it is connected.

## Verification checklist

- [ ] The evidence this skill promises actually exists: connection register entry with creation date and revocation path.
- [ ] The middle step was really done, not skipped: "rotate it if you change devices or suspect misuse".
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

This skill sits on documented Martin capability: calendar reading, creation, updating and rescheduling, including recurring events and Meet links (see [capabilities](../../capabilities.md)). The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.
