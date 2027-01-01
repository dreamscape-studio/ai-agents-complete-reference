# Boardy vs Big-AGI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Boardy

- Maker: NOT VERIFIED
- Type: Closed AI introduction service reached by message, email, and optional call; no public product API found (NOT VERIFIED as a formal statement — no official API/SDK page was found on 2026-12-25)
- Reference: [Boardy reference](../../agents/boardy/README.md) (889 files, 80 skills)
- Pricing snapshot: Free: talking to Boardy and receiving introductions cost nothing (checked 2026-12-29)
- Documented limits: You do not browse profiles or pick matches; Boardy decides fit, and the right person may not be in its network yet
- GitHub: No official public product repository found as of 2026-12-25; no star count is claimed

## Big-AGI

- Maker: Big-AGI (enricoros)
- Type: Open-source multi-model AI workspace for experts: switch models mid-chat with your own API keys or local servers, compare models side by side in Beam, and self-host or use the hosted free/Pro tiers
- Reference: [Big-AGI reference](../../agents/big-agi/README.md) (889 files, 80 skills)
- Pricing snapshot: Big-AGI Open (self-host): $0 software cost under MIT — you pay only for your infrastructure and model API usage
- Documented limits: Approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f
- GitHub: https://github.com/enricoros/big-AGI — 7,193 stars and 1,614 forks, measured 2027-01-01; licence: MIT; latest release v2.2.0 (2026-12-23). Vendor model counts vary between the repo description and README, so the exact supported-model count is NOT VERIFIED here

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
