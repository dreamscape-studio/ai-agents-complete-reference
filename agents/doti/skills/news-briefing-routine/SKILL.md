---
name: doti-news-briefing-routine
description: "News Briefing Routine with Doti, the texting AI assistant. Use when: You want a short scheduled headline roundup."
---

# News Briefing Routine (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You want a short scheduled headline roundup.

## Steps
1. Pick topics and sources to prefer or avoid; five headlines is a good cap.
2. Ask for one line per story plus a link, and why it matters to you.
3. Set weekday/time/time zone and a length limit.
4. Review after a week: cut topics you never open.

## Guardrail
Headline selection is editorial. Cross-check anything you will act on.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Research this for me: you want a short scheduled headline roundup. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by Tuesday 13 April, before 21:00; buy/book nothing."

**Run.** For you want a short scheduled headline roundup, Doti works the skill in order: (1) Pick topics and sources to prefer or avoid; five headlines is a good cap; (2) Ask for one line per story plus a link, and why it matters to you; (3) Set weekday/time/time zone and a length limit; (4) Review after a week: cut topics you never open. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (you want a short scheduled headline roundup), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Headline selection is editorial. Cross-check anything you will act on — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A confident summary rests on a stale page, a sponsored listing, or a review of a different model/variant.** Recovery: Require source links with dates, separate sponsored from organic results, and re-check the decisive spec on the maker's page.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in news briefing routine (doti), that means 'you want a short scheduled headline roundup' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Open the top option's source yourself and confirm price/spec/terms still match the report.
- [ ] Check every NOT VERIFIED flag is either resolved from an official source or accepted knowingly.
- [ ] Evidence for news briefing routine (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Pick topics and sources to prefer or avoid; five headlines is a good cap.
- [ ] The approval gate held: nothing in news briefing routine (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Prices and availability from research are re-checked at decision time; a report is a snapshot, not a quote.
- Personal details are not submitted to 'check eligibility' during research; that is a consequential action, not a lookup.
- Comparison criteria are written before results arrive, so the shortlist cannot quietly redefine 'best'.
- Doti-specific, applied to news briefing routine (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.

## Capability grounding

For news briefing routine (doti) (you want a short scheduled headline roundup), this skill rests on documented Doti capability: texting a request the way you would text a person; Doti keeps working in the background after you put your phone down and texts back a report of what it found and did (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
