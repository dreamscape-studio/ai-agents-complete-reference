---
name: doti-price-watch-texting
description: "Price Watch Texting with Doti, the texting AI assistant. Use when: You want a text when a price drops or stock returns."
---

# Price Watch Texting (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You want a text when a price drops or stock returns.

## Steps
1. Name the exact item, variant, seller, and target price.
2. Set check frequency and an end date; daily is usually enough.
3. Ask Doti to text the link and the price it saw, with the time checked.
4. Decide in advance: alert only, or buy under a stated ceiling with confirmation.

## Guardrail
A watched price is a snapshot, not a hold. Confirm at checkout before celebrating.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Research this for me: you want a text when a price drops or stock returns. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by the evening before 26 January; buy/book nothing."

**Run.** For you want a text when a price drops or stock returns, Doti works the skill in order: (1) Name the exact item, variant, seller, and target price; (2) Set check frequency and an end date; daily is usually enough; (3) Ask Doti to text the link and the price it saw, with the time checked; (4) Decide in advance: alert only, or buy under a stated ceiling with confirmation. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (you want a text when a price drops or stock returns), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **A watched price is a snapshot, not a hold. Confirm at checkout before celebrating — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Fine print (renewal, eligibility, exclusions) contradicts the headline claim and is only found after committing.** Recovery: Read the terms section that governs money and cancellation before any yes; quote the clause, not a paraphrase.
- **A price drop or bill alert fires on a stale or wrong-variant listing, so the 'saving' is not buyable.** Recovery: Open the source, confirm variant, stock, and total at checkout level before acting; log false alerts with dates and tighten the match rule.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in price watch texting (doti), that means 'you want a text when a price drops or stock returns' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Check every NOT VERIFIED flag is either resolved from an official source or accepted knowingly.
- [ ] Confirm at least one source is the maker/provider itself, not only reviews or listings.
- [ ] Evidence for price watch texting (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Name the exact item, variant, seller, and target price.
- [ ] The approval gate held: nothing in price watch texting (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Sponsored or affiliate content is labelled as such and never counted as independent evidence.
- Prices and availability from research are re-checked at decision time; a report is a snapshot, not a quote.
- Personal details are not submitted to 'check eligibility' during research; that is a consequential action, not a lookup.
- Doti-specific, applied to price watch texting (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- A ceiling is a hard stop, not a target: totals above it need a fresh explicit yes with the itemised breakdown visible.

## Capability grounding

For price watch texting (doti) (you want a text when a price drops or stock returns), this skill rests on documented Doti capability: product research and comparisons and reading fine print on real websites before you commit (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
