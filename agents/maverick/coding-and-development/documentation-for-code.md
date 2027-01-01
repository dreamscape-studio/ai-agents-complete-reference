# Maverick — Documentation for code (coding-and-development)

[Maverick overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Maverick

Maverick is hosted messaging-native personal assistant; beta reported. This coding-and-development guide is written for that shape and ties directly to your gitlab pipeline checks work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current gitlab pipeline checks setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Document how to build, run and test before documenting internals.
2. Show one worked example with real input and output.
3. Note configuration, limits and known failure modes explicitly.
4. Update docs in the same change as the code they describe.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: beta status, exact integration catalogue, country availability and free-tier allowances are NOT VERIFIED from a current official pricing page.

## Evidence of done

- The documentation for code artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Beta status, exact integration catalogue, country availability and free-tier allowances are NOT VERIFIED from a current official pricing page
- iMessage-first means Android users depend on the Telegram route; WhatsApp is NOT VERIFIED
- Approval prompts reduce, but do not remove, the risk of approving a wrong action quickly
- Vendor claims are documented claims, not independent tests.
