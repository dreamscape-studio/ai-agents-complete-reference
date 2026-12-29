---
name: doti-source-checking
description: "Source Checking with Doti, the texting AI assistant. Use when: Doti gave you a claim you intend to rely on."
---

# Source Checking (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Doti gave you a claim you intend to rely on.

## Steps
1. Ask for the primary source link behind each load-bearing claim.
2. Ask what the source does not say and where sources disagree.
3. Check publication dates; old pages describe old prices and rules.
4. For money, health, or legal claims, verify with the institution itself.

## Guardrail
AI responses can be incorrect, per the App Store listing. Confidence is not a source.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Research this for me: doti gave you a claim you intend to rely on. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by the evening before 30 January; buy/book nothing."

**Run.** For doti gave you a claim you intend to rely on, Doti works the skill in order: (1) Ask for the primary source link behind each load-bearing claim; (2) Ask what the source does not say and where sources disagree; (3) Check publication dates; old pages describe old prices and rules; (4) For money, health, or legal claims, verify with the institution itself. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (doti gave you a claim you intend to rely on), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **AI responses can be incorrect, per the App Store listing. Confidence is not a source — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Options are ranked on criteria you never stated, so the 'best' pick optimises the wrong thing.** Recovery: State criteria and weights up front and have the ranking show its scoring against them.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in source checking (doti), that means 'doti gave you a claim you intend to rely on' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm at least one source is the maker/provider itself, not only reviews or listings.
- [ ] Open the top option's source yourself and confirm price/spec/terms still match the report.
- [ ] Evidence for source checking (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Ask for the primary source link behind each load-bearing claim.
- [ ] The approval gate held: nothing in source checking (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Personal details are not submitted to 'check eligibility' during research; that is a consequential action, not a lookup.
- Comparison criteria are written before results arrive, so the shortlist cannot quietly redefine 'best'.
- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.
- Doti-specific, applied to source checking (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.

## Capability grounding

For source checking (doti) (doti gave you a claim you intend to rely on), this skill rests on documented Doti capability: product research and comparisons and reading fine print on real websites before you commit (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
