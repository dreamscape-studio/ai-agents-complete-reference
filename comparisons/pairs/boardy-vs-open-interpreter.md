# Boardy vs Open Interpreter

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Boardy

- Maker: NOT VERIFIED
- Type: Closed AI introduction service reached by message, email, and optional call; no public product API found (NOT VERIFIED as a formal statement — no official API/SDK page was found on 2026-12-25)
- Reference: [Boardy reference](../../agents/boardy/README.md) (889 files, 80 skills)
- Pricing snapshot: Free: talking to Boardy and receiving introductions cost nothing (checked 2026-12-29)
- Documented limits: You do not browse profiles or pick matches; Boardy decides fit, and the right person may not be in its network yet
- GitHub: No official public product repository found as of 2026-12-25; no star count is claimed

## Open Interpreter

- Maker: Open Interpreter project, created by Killian Lucas
- Type: Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app
- Reference: [Open Interpreter reference](../../agents/open-interpreter/README.md) (889 files, 80 skills)
- Pricing snapshot: Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees
- Documented limits: Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals
- GitHub: Official repository openinterpreter/openinterpreter: 69,166 stars, 5,960 forks, measured 2026-12-31 via GitHub

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
