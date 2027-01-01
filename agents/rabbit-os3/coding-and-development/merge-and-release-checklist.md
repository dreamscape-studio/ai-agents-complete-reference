# rabbit OS3 — Merge and release checklist (coding-and-development)

[rabbit OS3 overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for rabbit OS3

rabbit OS3 is cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware. This coding-and-development guide is written for that shape and ties directly to your meeting notes to tasks work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current meeting notes to tasks setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm review approval, green CI and no unresolved comments.
2. Check version bump, changelog entry and migration notes are present.
3. Verify no secrets, debug flags or licence-incompatible code slipped in.
4. Tag the release and keep a rollback path ready before announcing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: high-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes.

## Evidence of done

- The merge and release checklist artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes
- Hybrid cloud design: chats, memory and task content pass through rabbit/model provider even when execution is local
- Terms were reported in Sep 2026 as technical preview/beta not for production/regulated/safety-critical use; current status NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
