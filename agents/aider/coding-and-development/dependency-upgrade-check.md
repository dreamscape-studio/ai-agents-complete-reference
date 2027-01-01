# Aider — Dependency upgrade check (coding-and-development)

[Aider overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Aider

Aider is open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM. This coding-and-development guide is written for that shape and ties directly to your code chat mode workflow work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current code chat mode workflow setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Read the changelog for breaking changes before upgrading.
2. Check the licence of the new version and any new transitive packages.
3. Upgrade one dependency at a time and run the full test suite.
4. Pin exact versions and record why the upgrade was accepted.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: a capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings.

## Evidence of done

- The dependency upgrade check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings
- Hosted-model token costs vary with repository context, added files, chat history, and model choice, so monthly spend is not fixed
- Edit quality depends heavily on the selected model and can produce incorrect or incomplete changes that require review and testing
- Vendor claims are documented claims, not independent tests.
