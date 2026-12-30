# Orbits vs LocalAI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Orbits

- Maker: Nemus AI, Inc.; founded by Nomaan Ahmed (CEO) and Erik Tillberg (CTO); Toronto and San Francisco per the company announcement
- Type: Managed household app plus text/group-chat agent; shared Home and private You spaces
- Reference: [Orbits reference](../../agents/orbits/README.md) (801 files, 80 skills)
- Pricing snapshot: **Homepage offer:** sign up today and use Orbits for free; subscriptions will be introduced for new users later, and people who join today are told Orbits will stay free for them. Conditions and duration of that promise are NOT VERIFIED beyond the homepage wording.; **App Store listing (US, checked 2026-12-25):** free download with in-app purchases; the listing says the described features require an Orbits subscription. Memberships listed at **$3.99**, **$9.99** and **$89.99**. Billing periods and trial lengths were not shown in the listing text fetched, so periods are NOT VERIFIED here; secondary listings have described weekly, monthly and yearly periods, which must be confirmed at checkout.; **Terms:** paid plans unlock premium features; features, prices, billing periods and any free trial are shown at purchase and may vary by region, platform or promotion. Subscriptions auto-renew unless cancelled before the period ends; a trial converts to paid unless cancelled in time. Manage or cancel through the platform where you bought it (App Store or Google Play). Payments are non-refundable except where law or store policy requires otherwise.
- Documented limits: Users must be at least 18 (or legal age in their jurisdiction) under the terms.; Text features process registered phone numbers only.
- GitHub: No official public product repository found as of 2026-12-25; no star count is claimed

## LocalAI

- Maker: LocalAI community (mudler)
- Type: Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs
- Reference: [LocalAI reference](../../agents/localai/README.md) (801 files, 80 skills)
- Pricing snapshot: Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED); Running costs: your hardware, electricity and model downloads; GPU optional; Model costs: none for local weights, but each model's licence governs commercial use
- Documented limits: More an engine and platform than a turnkey consumer assistant: setup and model choice are on you; Model licences vary and some bar commercial use; the MIT code licence does not cover weights
- GitHub: https://github.com/mudler/LocalAI — 51,232 stars and 4,764 forks, measured 2026-12-30; licence: MIT for the LocalAI code, model weights and backends under their own licences

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
