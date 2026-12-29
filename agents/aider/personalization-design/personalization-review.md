# Aider — Personalization review (personalization-design)

[Aider overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Aider

Aider is open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM. This personalization-design guide is written for that shape and ties directly to your copy paste web chat workflow work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current copy paste web chat workflow setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Review the full preference profile with the user.
2. Delete, correct or confirm each block.
3. Check for sensitive inferences that should not exist.
4. Schedule the next review and record decisions.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: a capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings.

## Evidence of done

- The personalization review artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings
- Hosted-model token costs vary with repository context, added files, chat history, and model choice, so monthly spend is not fixed
- Edit quality depends heavily on the selected model and can produce incorrect or incomplete changes that require review and testing
- Vendor claims are documented claims, not independent tests.
