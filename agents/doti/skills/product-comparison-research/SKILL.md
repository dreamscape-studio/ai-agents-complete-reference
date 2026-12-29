---
name: doti-product-comparison-research
description: "Product Comparison Research with Doti, the texting AI assistant. Use when: You want Doti to compare products under a budget, its documented research pattern."
---

# Product Comparison Research (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You want Doti to compare products under a budget, its documented research pattern.

## Steps
1. Give budget, use case, and the three criteria that actually decide it.
2. Ask for a short ranked table plus source links, best pick first with reasons.
3. Require prices with the date checked and the seller named.
4. Say explicitly: research only, do not buy or reserve anything.

## Guardrail
Prices and stock change. Re-check the winning item yourself before paying.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Research this for me: you want Doti to compare products under a budget, its documented research pattern. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by Thursday 25 February, before 19:00; buy/book nothing."

**Run.** For you want Doti to compare products under a budget, its documented research pattern, Doti works the skill in order: (1) Give budget, use case, and the three criteria that actually decide it; (2) Ask for a short ranked table plus source links, best pick first with reasons; (3) Require prices with the date checked and the seller named; (4) Say explicitly: research only, do not buy or reserve anything. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (you want Doti to compare products under a budget, its documented research pattern), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Prices and stock change. Re-check the winning item yourself before paying — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Fine print (renewal, eligibility, exclusions) contradicts the headline claim and is only found after committing.** Recovery: Read the terms section that governs money and cancellation before any yes; quote the clause, not a paraphrase.
- **A price drop or bill alert fires on a stale or wrong-variant listing, so the 'saving' is not buyable.** Recovery: Open the source, confirm variant, stock, and total at checkout level before acting; log false alerts with dates and tighten the match rule.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in product comparison research (doti), that means 'you want Doti to compare products under a budget, its documented research pattern' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Check every NOT VERIFIED flag is either resolved from an official source or accepted knowingly.
- [ ] Confirm at least one source is the maker/provider itself, not only reviews or listings.
- [ ] Evidence for product comparison research (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Give budget, use case, and the three criteria that actually decide it.
- [ ] The approval gate held: nothing in product comparison research (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Sponsored or affiliate content is labelled as such and never counted as independent evidence.
- Prices and availability from research are re-checked at decision time; a report is a snapshot, not a quote.
- Personal details are not submitted to 'check eligibility' during research; that is a consequential action, not a lookup.
- Doti-specific, applied to product comparison research (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- A ceiling is a hard stop, not a target: totals above it need a fresh explicit yes with the itemised breakdown visible.

## Capability grounding

For product comparison research (doti) (you want Doti to compare products under a budget, its documented research pattern), this skill rests on documented Doti capability: product research and comparisons and reading fine print on real websites before you commit (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
