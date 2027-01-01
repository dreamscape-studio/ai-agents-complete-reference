# Rene — Documentation for code (coding-and-development)

[Rene overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Rene

Rene is hosted messaging personal agent, currently positioned as a personal health/life-planning agent. This coding-and-development guide is written for that shape and ties directly to your group plan decision drafts work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current group plan decision drafts setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Document how to build, run and test before documenting internals.
2. Show one worked example with real input and output.
3. Note configuration, limits and known failure modes explicitly.
4. Update docs in the same change as the code they describe.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: paid pricing, free limits, credits and entitlements are not clearly published on the official website.

## Evidence of done

- The documentation for code artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Paid pricing, free limits, credits and entitlements are not clearly published on the official website
- Terms describe Rene as new/experimental; features may change or be removed
- Outputs can be incomplete or inaccurate; not a substitute for medical, legal, financial, safety or emergency advice
- Vendor claims are documented claims, not independent tests.
