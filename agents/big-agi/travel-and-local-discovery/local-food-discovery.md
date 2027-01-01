# Big-AGI — Local food discovery (travel-and-local-discovery)

[Big-AGI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Big-AGI

Big-AGI is open-source multi-model AI workspace for experts: switch models mid-chat with your own API keys or local servers, compare models side by side in Beam, and self-host or use the hosted free/Pro tiers. This travel-and-local-discovery guide is written for that shape and ties directly to your localai integration work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current localai integration setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Ask locals and recent reviews, not only top-rated lists.
2. Check opening hours and booking needs on the day itself.
3. Note dietary requirements and allergen information in advance.
4. Carry a payment method the venue actually accepts.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f.

## Evidence of done

- The local food discovery artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f
- Free software, paid inference: every hosted model call is billed to your own provider keys, and Beam multiplies that cost by the number of models compared
- Self-hosting means you own updates, backups, access control and key storage; there is no managed safety net on the open tier
- Vendor claims are documented claims, not independent tests.
