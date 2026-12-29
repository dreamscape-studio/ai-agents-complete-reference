---
name: doti-fine-print-reading
description: "Fine Print Reading with Doti, the texting AI assistant. Use when: A subscription, contract, or booking page hides costs in small text."
---

# Fine Print Reading (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
A subscription, contract, or booking page hides costs in small text.

## Steps
1. Send the exact page or document, not just the product name.
2. Ask specifically for renewal, cancellation, fees, deadlines, and lock-in.
3. Require exact quoted wording for anything that could cost you money.
4. Ask what is NOT stated; silence in terms is also information.

## Guardrail
A summary can soften a clause. Read the quoted wording yourself before agreeing.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Research this for me: a subscription, contract, or booking page hides costs in small text. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by Friday 15 October at 11:00; buy/book nothing."

**Run.** For a subscription, contract, or booking page hides costs in small text, Doti works the skill in order: (1) Send the exact page or document, not just the product name; (2) Ask specifically for renewal, cancellation, fees, deadlines, and lock-in; (3) Require exact quoted wording for anything that could cost you money; (4) Ask what is NOT stated; silence in terms is also information. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (a subscription, contract, or booking page hides costs in small text), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **A summary can soften a clause. Read the quoted wording yourself before agreeing — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Options are ranked on criteria you never stated, so the 'best' pick optimises the wrong thing.** Recovery: State criteria and weights up front and have the ranking show its scoring against them.
- **A recurring charge renews during the watch window because the reminder arrived after the billing date.** Recovery: Set the alert at least one billing cycle early and record the cancel-by date, not just the charge date.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in fine print reading (doti), that means 'a subscription, contract, or booking page hides costs in small text' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm at least one source is the maker/provider itself, not only reviews or listings.
- [ ] Open the top option's source yourself and confirm price/spec/terms still match the report.
- [ ] Evidence for fine print reading (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Send the exact page or document, not just the product name.
- [ ] The approval gate held: nothing in fine print reading (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Prices and availability from research are re-checked at decision time; a report is a snapshot, not a quote.
- Personal details are not submitted to 'check eligibility' during research; that is a consequential action, not a lookup.
- Comparison criteria are written before results arrive, so the shortlist cannot quietly redefine 'best'.
- Doti-specific, applied to fine print reading (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.

## Capability grounding

For fine print reading (doti) (a subscription, contract, or booking page hides costs in small text), this skill rests on documented Doti capability: product research and comparisons and reading fine print on real websites before you commit (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
