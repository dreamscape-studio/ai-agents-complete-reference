---
name: doti-gift-research
description: "Gift Research with Doti, the texting AI assistant. Use when: A gift needs thought, budget discipline, and a deadline."
---

# Gift Research (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
A gift needs thought, budget discipline, and a deadline.

## Steps
1. Give recipient context from memory notes, budget, and delivery deadline.
2. Ask for three ideas at different price points with links and shipping times.
3. Require return terms in the comparison.
4. Approve the exact item before any purchase step.

## Guardrail
Delivery estimates are not promises. Order early for fixed dates.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Research this for me: a gift needs thought, budget discipline, and a deadline. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by Sunday 17 January evening; buy/book nothing."

**Run.** For a gift needs thought, budget discipline, and a deadline, Doti works the skill in order: (1) Give recipient context from memory notes, budget, and delivery deadline; (2) Ask for three ideas at different price points with links and shipping times; (3) Require return terms in the comparison; (4) Approve the exact item before any purchase step. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (a gift needs thought, budget discipline, and a deadline), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Delivery estimates are not promises. Order early for fixed dates — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Fine print (renewal, eligibility, exclusions) contradicts the headline claim and is only found after committing.** Recovery: Read the terms section that governs money and cancellation before any yes; quote the clause, not a paraphrase.
- **A price drop or bill alert fires on a stale or wrong-variant listing, so the 'saving' is not buyable.** Recovery: Open the source, confirm variant, stock, and total at checkout level before acting; log false alerts with dates and tighten the match rule.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in gift research (doti), that means 'a gift needs thought, budget discipline, and a deadline' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Check every NOT VERIFIED flag is either resolved from an official source or accepted knowingly.
- [ ] Confirm at least one source is the maker/provider itself, not only reviews or listings.
- [ ] Evidence for gift research (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Give recipient context from memory notes, budget, and delivery deadline.
- [ ] The approval gate held: nothing in gift research (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Comparison criteria are written before results arrive, so the shortlist cannot quietly redefine 'best'.
- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.
- Sponsored or affiliate content is labelled as such and never counted as independent evidence.
- Doti-specific, applied to gift research (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- A ceiling is a hard stop, not a target: totals above it need a fresh explicit yes with the itemised breakdown visible.

## Capability grounding

For gift research (doti) (a gift needs thought, budget discipline, and a deadline), this skill rests on documented Doti capability: product research and comparisons and reading fine print on real websites before you commit (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
