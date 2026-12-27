# Khoj — Third party access (privacy-control)

[Khoj overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Khoj

Khoj is self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations. This privacy-control guide is written for that shape and ties directly to your vector search tuning work: use the documented surface, not a demo. Checked 2026-12-27; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current vector search tuning setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Inventory what data the agent holds and what each connection can reach.
2. Remove access you no longer use; least privilege first.
3. Run the deletion and export paths before you depend on them.
4. Write the rules for sensitive topics and other people's data.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali
- Khoj Cloud is shut down; self-hosting means you run, secure, back up and upgrade the server
- AGPL-3.0 copyleft: network-facing modified deployments must offer source; unsuitable for closed embedding without advice
- Vendor claims are documented claims, not independent tests.
