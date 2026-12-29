---
name: doti-slack-catchup-deep-dive-routine
description: "Slack Catch-Up: Deep-dive Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Slack Catch-Up: Deep-dive Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for deep-dive routine work centred on slack catch-up. Documented basis: Slack is named among connected tools on the homepage. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Workspaces and channels in scope
- What a catch-up summary must include
- Messages Doti must never send for you
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Summarise one busy channel and check against the original
2. Tune length until quiet days stay short
3. Keep posting rights off until summaries are trusted

## Guardrails specific to this skill
- Design against: A summary missing the decision buried in a thread.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Posting in Slack in your name waits for your exact-text approval. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Summary checked against channel history with misses noted. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A summary missing the decision buried in a thread.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Work this inbox/thread for me: deep-dive routine work centred on slack catch-up. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by the evening before 26 April."

**Run.** For deep-dive routine work centred on slack catch-up, Doti works the skill in order: (1) Summarise one busy channel and check against the original; (2) Tune length until quiet days stay short; (3) Keep posting rights off until summaries are trusted. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (deep-dive routine work centred on slack catch-up), plus a plain statement of anything still open. That matches this skill's evidence bar: Summary checked against channel history with misses noted. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **A summary missing the decision buried in a thread — the named risk for slack catch-up: deep-dive routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in slack catch-up: deep-dive routine, that means 'deep-dive routine work centred on slack catch-up' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Spot-check the highest-stakes thread against the original message, not the triage summary.
- [ ] Confirm no thread was archived, muted, or labelled beyond the rules you approved.
- [ ] Evidence for slack catch-up: deep-dive routine is present and checked at the source: Summary checked against channel history with misses noted.
- [ ] Inputs for slack catch-up: deep-dive routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in slack catch-up: deep-dive routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Do not widen mailbox/channel access to solve one thread; narrowest scope, read-only first where offered.
- Doti-specific, applied to slack catch-up: deep-dive routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For slack catch-up: deep-dive routine (deep-dive routine work centred on slack catch-up), this skill rests on documented Doti capability: broader Google access depending on permissions: Drive, Docs, Sheets, Slides and Tasks (create/update/complete/delete), per the privacy policy (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
