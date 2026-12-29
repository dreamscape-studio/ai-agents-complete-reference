---
name: doti-local-services-research
description: "Local Services Research with Doti, the texting AI assistant. Use when: You need a tradesperson, clinic, or service near you."
---

# Local Services Research (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You need a tradesperson, clinic, or service near you.

## Steps
1. Give location radius, urgency, and licensing or insurance requirements.
2. Ask for three options with ratings, review counts, and contact routes.
3. Ask Doti to flag sponsored listings and review patterns that look fake.
4. You make the call or approve the exact message before Doti contacts anyone.

## Guardrail
Review scores are gameable. Verify licences and identity before anyone enters your home.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Research this for me: you need a tradesperson, clinic, or service near you. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by Saturday 07 August, before 17:00; buy/book nothing."

**Run.** For you need a tradesperson, clinic, or service near you, Doti works the skill in order: (1) Give location radius, urgency, and licensing or insurance requirements; (2) Ask for three options with ratings, review counts, and contact routes; (3) Ask Doti to flag sponsored listings and review patterns that look fake; (4) You make the call or approve the exact message before Doti contacts anyone. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (you need a tradesperson, clinic, or service near you), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Review scores are gameable. Verify licences and identity before anyone enters your home — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Options are ranked on criteria you never stated, so the 'best' pick optimises the wrong thing.** Recovery: State criteria and weights up front and have the ranking show its scoring against them.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in local services research (doti), that means 'you need a tradesperson, clinic, or service near you' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm at least one source is the maker/provider itself, not only reviews or listings.
- [ ] Open the top option's source yourself and confirm price/spec/terms still match the report.
- [ ] Evidence for local services research (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Give location radius, urgency, and licensing or insurance requirements.
- [ ] The approval gate held: nothing in local services research (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.
- Sponsored or affiliate content is labelled as such and never counted as independent evidence.
- Prices and availability from research are re-checked at decision time; a report is a snapshot, not a quote.
- Doti-specific, applied to local services research (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.

## Capability grounding

For local services research (doti) (you need a tradesperson, clinic, or service near you), this skill rests on documented Doti capability: product research and comparisons and reading fine print on real websites before you commit (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
