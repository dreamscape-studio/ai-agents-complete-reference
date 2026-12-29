# Open WebUI — Source priority rules (context-engineering)

[Open WebUI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Open WebUI

Open WebUI is self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls. This context-engineering guide is written for that shape and ties directly to your enterprise licence decision work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current enterprise licence decision setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Rank sources: user statement, primary document, memory, web.
2. State which source wins on conflict, per topic.
3. Require the agent to cite the winning source.
4. Test with a planted conflict and check the citation.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT.

## Evidence of done

- The source priority rules artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT
- Enterprise pricing is not published (custom quote) — NOT VERIFIED; budget holders must contact the vendor
- It is a large web application you must patch, back up and secure yourself; frequent releases and security advisories mean upgrade discipline is required
- Vendor claims are documented claims, not independent tests.
