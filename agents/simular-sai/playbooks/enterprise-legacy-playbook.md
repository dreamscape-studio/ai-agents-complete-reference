# Playbook: enterprise legacy systems with Sai

[Simular Sai overview](../README.md) | [playbooks index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Outcome
Legacy Windows/mainframe work under enterprise controls.

## Setup
Machine: its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work. Connect tools under Abilities → Tools where a native connection exists; otherwise plan on GUI operation. Write the governing Skill before the second run, not after the tenth.

## Run sequence
1. Windows 365/Enterprise controls verified first.
2. Read-only inquiry before update transactions.
3. Audit trails and replay.
4. SSO/RBAC scope confirmed, gaps NOT VERIFIED.

## Approvals and exceptions
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. Exceptions queue in Sai Needs You with the exact blocker; the playbook owner clears the queue on a stated rhythm, including phone approvals only for decisions whose evidence was already reviewed.

## Measure
Credits per run, approval wait time, defect rate in spot-checked artifacts, and minutes of human time actually saved. Vendor-reported replay savings (90%+ fewer tokens on long repeat tasks) are a hypothesis to test against your History, not a budget input.
