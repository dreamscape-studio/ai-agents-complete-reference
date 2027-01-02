# Reclaim vs CrewAI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Reclaim

- Maker: Dropbox (Reclaim.ai)
- Type: AI calendar and scheduling assistant layered on Google Calendar or Outlook that auto-schedules focus time, habits, tasks, buffers and smart meetings by priority
- Reference: [Reclaim reference](../../agents/reclaim/README.md) (933 files, 80 skills)
- Pricing snapshot: Lite: free forever, 1 user — 1-week scheduling range, up to 2 connected calendars, 1 Scheduling Link, 1 Habit, Google Tasks
- Documented limits: Auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly
- GitHub: No official public product repository found as of 2026-12-31; proprietary SaaS (Dropbox), no open-source licence, no star count claimed

## CrewAI

- Maker: CrewAI, Inc.
- Type: Open-source Python framework for multi-agent systems: role-based Crews of agents plus event-driven Flows, with the commercial CrewAI AMP platform for deployment and governance
- Reference: [CrewAI reference](../../agents/crewai/README.md) (933 files, 80 skills)
- Pricing snapshot: Open-source framework: $0 software cost under MIT — you run it on your infrastructure and pay your model provider (checked 2027-01-02)
- Documented limits: Approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval
- GitHub: https://github.com/crewAIInc/crewAI — 62,472 stars measured 2026-12-17; licence: MIT; release 1.15.56; requires Python 3.10 or newer and below 3.14

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
