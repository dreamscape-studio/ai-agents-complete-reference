# NextChat — Medication reminder setup (health-and-wellbeing)

[NextChat overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for NextChat

NextChat is open-source multi-provider AI chat client for web, desktop and mobile: one-click or Docker deployment with your own API keys, prompt masks, plugins, artifacts and optional MCP — with a stale-release security warning (see limits). This health-and-wellbeing guide is written for that shape and ties directly to your conversation export work: use the documented surface, not a demo. Checked 2027-01-02; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current conversation export setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Copy the schedule from the prescription label, not from memory.
2. Set reminders with a buffer before each dose.
3. Decide what a missed-dose note should say; never improvise doses.
4. Review weekly and report side effects to your clinician.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: dO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment.

## Evidence of done

- The medication reminder setup artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- DO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment
- Release cadence is a risk in itself: no tagged release since 2025-07-29 while main keeps changing, so pinning to a release and tracking main are both maintenance burdens
- Access control is a shared access code, not per-user accounts; anyone with the code can spend your API keys
- Vendor claims are documented claims, not independent tests.
