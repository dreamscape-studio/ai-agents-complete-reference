# Playbook: developer platform with Sai API

[Simular Sai overview](../README.md) | [playbooks index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Outcome
Give code and coding agents an autonomous computer.

## Setup
Machine: your own Windows PC via BYOD when a logged-in desktop app or local network resource is required, with sensitive apps closed first. Connect tools under Abilities → Tools where a native connection exists; otherwise plan on GUI operation. Write the governing Skill before the second run, not after the tenth.

## Run sequence
1. API key hygiene.
2. Structured-output tasks.
3. Approval callbacks.
4. MCP delegation for GUI steps.
5. Usage logging per task.

## Approvals and exceptions
Anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. Exceptions queue in Sai Needs You with the exact blocker; the playbook owner clears the queue on a stated rhythm, including phone approvals only for decisions whose evidence was already reviewed.

## Measure
Credits per run, approval wait time, defect rate in spot-checked artifacts, and minutes of human time actually saved. Vendor-reported replay savings (90%+ fewer tokens on long repeat tasks) are a hypothesis to test against your History, not a budget input.
