---
name: folk-code-requests-verification-routine
description: "Code Writing Requests: Verification Routine for Folk, grounded in documented capabilities checked 2026-12-25."
---

# Code Writing Requests: Verification Routine

[Folk overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for verification routine work centred on code writing requests. Documented basis: terms describe writing code and using tools on request. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Repository or file scope
- Test command and review standard
- Secrets that must never enter the thread
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Brief with acceptance criteria
2. Require diff and test output
3. Review before using the code anywhere real

## Guardrails specific to this skill
- Design against: Plausible code with a subtle security flaw.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Deploying or merging code waits for your review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Diff reviewed with test evidence. Check it against the source system, not against Folk's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Plausible code with a subtle security flaw.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.


## Worked example

**Input.** You message Folk: "Run this as a bounded task: verification routine work centred on code writing requests. Work on a branch/copy, show me the diff and test results before anything merges or deploys, and stop at needs-review by the evening before 02 September."

**Run.** For verification routine work centred on code writing requests, Folk works the skill in order: (1) Brief with acceptance criteria; (2) Require diff and test output; (3) Review before using the code anywhere real. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a diff or pull request link with test output, files changed, and what was explicitly not tested, tied to this job (verification routine work centred on code writing requests), plus a plain statement of anything still open. That matches this skill's evidence bar: Diff reviewed with test evidence. Check it against the source system, not against Folk's own summary of itself.

## Failure modes and recovery

- **Plausible code with a subtle security flaw — the named risk for code writing requests: verification routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A licence obligation (for example AGPL network-use terms) is missed because the code was treated as 'just open source'.** Recovery: Record the licence of every component touched and check obligations before modifying, hosting, or redistributing.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in code writing requests: verification routine, that means 'verification routine work centred on code writing requests' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Re-run or inspect test output from the target environment, and note what remains NOT TESTED.
- [ ] Confirm no secrets, customer data, or out-of-scope files appear in the final diff.
- [ ] Evidence for code writing requests: verification routine is present and checked at the source: Diff reviewed with test evidence.
- [ ] Inputs for code writing requests: verification routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in code writing requests: verification routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Secrets and keys never enter the repo, chat, or task text; use the platform's secret store and rotate anything exposed.
- Production credentials and customer data never enter a delegated coding task, even for debugging.
- Merging, deploying, publishing, or widening repo access waits for your explicit yes on the actual diff.
- Folk-specific, applied to code writing requests: verification routine: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For code writing requests: verification routine (verification routine work centred on code writing requests), this skill rests on documented Folk capability: messaging-native contact in the iOS app, on the web, or over iMessage, Telegram or WhatsApp, where characters and routines can text you first (good-morning messages, check-ins, reminders) and do not text at night per the FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
