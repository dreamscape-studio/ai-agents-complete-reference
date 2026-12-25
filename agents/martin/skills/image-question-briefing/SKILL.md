---
name: martin-image-question-briefing
description: Image Question Briefing with Martin, the single-user executive-assistant style agent. Use when analysing an image, for example a photographed notice or whiteboard.
---

# Image Question Briefing (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Analysing an image, for example a photographed notice or whiteboard.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Say what to extract: dates, names, amounts, action items
2. Ask Martin to mark anything illegible instead of guessing
3. Confirm extracted dates against your calendar before acting
4. Keep the original image as the record

## Guardrail
Illegible text guessed confidently is worse than admitted uncertainty.

## Evidence of done
Extraction with illegible parts flagged.

## Worked example

Scenario: a 12-page PDF plus a spreadsheet whose totals must agree before either is shared with Sam. The job is image question briefing. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "image question briefing", gathered before the request is sent
- Plus, stated up front: the exact file version, which pages or sheets matter, and who the output may be shown to.

Request: "Image question briefing. Constraints: the exact file version, which pages or sheets matter, and who the output may be shown to. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Extraction with illegible parts flagged, produced for the Friday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — illegible text guessed confidently is worse than admitted uncertainty.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The summary is built from an older version of the file while a newer one sits in the same folder.** Recovery: pin the file by name, date and size in the request, and have the agent quote those back before summarising.
- **Numbers are lifted from a table but a footnote or second sheet reverses their meaning.** Recovery: require every quoted figure to carry its page or cell reference so you can check it in seconds.
- **Sharing settings are widened to 'anyone with the link' to make delivery easier.** Recovery: share to named people only, then verify the sharing list after the change.

## Verification checklist

- [ ] The evidence this skill promises actually exists: extraction with illegible parts flagged.
- [ ] The middle step was really done, not skipped: "confirm extracted dates against your calendar before acting".
- [ ] The file version summarised is the version you named.
- [ ] Quoted figures carry page or cell references and check out.
- [ ] The sharing list after the change contains only intended people.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Redact identifiers the recipient does not need before a file leaves your accounts.
- Sharing changes name the exact people added or removed; link-wide access is never the shortcut.
- The original file is never edited in place when a copy would do.
- Martin-specific boundary: contact texting/calling needs phone-number connection and iOS contact sync (no Android app was found), key background features are Pro-only, and continuity is NOT VERIFIED — secondary reporting says the founders pivoted in Jan 2026 while plans remained on sale, with no official status notice found. Keep your own copies of anything this skill produces so a pivot or shutdown cannot take it with it (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Martin capability: research tasks; and image analysis and PDF/TXT/CSV parsing (see [capabilities](../../capabilities.md)). The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.
