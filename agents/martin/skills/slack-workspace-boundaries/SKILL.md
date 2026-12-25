---
name: martin-slack-workspace-boundaries
description: Slack Workspace Boundaries with Martin, the single-user executive-assistant style agent. Use when up to five Slack workspaces are reported in a secondary summary; treat the number as NOT VERIFIED.
---

# Slack Workspace Boundaries (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Up to five Slack workspaces are reported in a secondary summary; treat the number as NOT VERIFIED.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Connect workspaces one at a time, personal before employer
2. Check employer policy before connecting a work workspace
3. Limit Martin to DMs and mentions you specify
4. Review what it posted in your name weekly

## Guardrail
Your employer's messages are not yours to share with a personal assistant by default.

## Evidence of done
Workspace list with policy check noted.

## Worked example

Scenario: an old export containing school names, phone numbers and health notes that someone has asked you to forward 'for context'. The job is slack workspace boundaries. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "slack workspace boundaries", gathered before the request is sent
- Plus, stated up front: what the recipient actually needs, what must never leave the household, and where the original is kept.

Request: "Slack workspace boundaries. Constraints: what the recipient actually needs, what must never leave the household, and where the original is kept. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Workspace list with policy check noted, produced for the Thursday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — your employer's messages are not yours to share with a personal assistant by default.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **Redaction removes names but leaves phone numbers, school names or dates that re-identify people.** Recovery: search the redacted copy for known identifiers before sending, and record that the search was done.
- **Access is granted for one task and never expires, so a helper keeps seeing family data months later.** Recovery: set an expiry or review date when access is granted, and check it on that date.
- **Deletion is requested from the agent but copies remain in exports, threads or backups.** Recovery: list every place the data lives and confirm deletion or retention in each, marking unconfirmed ones NOT VERIFIED.

## Verification checklist

- [ ] The evidence this skill promises actually exists: workspace list with policy check noted.
- [ ] The middle step was really done, not skipped: "limit Martin to DMs and mentions you specify".
- [ ] The shared copy was searched for known identifiers after redaction.
- [ ] Every access grant has an owner, purpose and expiry.
- [ ] Deletion or retention is confirmed per location, not assumed.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Share the smallest slice that does the job; full exports are never the answer to a small question.
- Children's data gets the strictest boundary: named people, named purpose, expiry date.
- Keep the unredacted original separately, with tighter access than any copy you share.
- Martin-specific boundary: contact texting/calling needs phone-number connection and iOS contact sync (no Android app was found), key background features are Pro-only, and continuity is NOT VERIFIED — secondary reporting says the founders pivoted in Jan 2026 while plans remained on sale, with no official status notice found. Keep your own copies of anything this skill produces so a pivot or shutdown cannot take it with it (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Martin capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.
