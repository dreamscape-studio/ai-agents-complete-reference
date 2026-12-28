# Aider — Capture workflow (knowledge-management)

[Aider overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Aider

Aider is open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM. This knowledge-management guide is written for that shape and ties directly to your aider installation with aider install work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current aider installation with aider install setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Name one source of truth per topic; copies are caches, not truth.
2. Capture with source, date and owner so retrieval can be trusted later.
3. Test retrieval with real questions before adding more material.
4. Sweep stale knowledge on a schedule; wrong-but-findable is worse than missing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: a capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings
- Hosted-model token costs vary with repository context, added files, chat history, and model choice, so monthly spend is not fixed
- Edit quality depends heavily on the selected model and can produce incorrect or incomplete changes that require review and testing
- Vendor claims are documented claims, not independent tests.
