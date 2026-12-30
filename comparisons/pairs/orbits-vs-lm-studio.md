# Orbits vs LM Studio

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Orbits

- Maker: Nemus AI, Inc.; founded by Nomaan Ahmed (CEO) and Erik Tillberg (CTO); Toronto and San Francisco per the company announcement
- Type: Managed household app plus text/group-chat agent; shared Home and private You spaces
- Reference: [Orbits reference](../../agents/orbits/README.md) (801 files, 80 skills)
- Pricing snapshot: **Homepage offer:** sign up today and use Orbits for free; subscriptions will be introduced for new users later, and people who join today are told Orbits will stay free for them. Conditions and duration of that promise are NOT VERIFIED beyond the homepage wording.; **App Store listing (US, checked 2026-12-25):** free download with in-app purchases; the listing says the described features require an Orbits subscription. Memberships listed at **$3.99**, **$9.99** and **$89.99**. Billing periods and trial lengths were not shown in the listing text fetched, so periods are NOT VERIFIED here; secondary listings have described weekly, monthly and yearly periods, which must be confirmed at checkout.; **Terms:** paid plans unlock premium features; features, prices, billing periods and any free trial are shown at purchase and may vary by region, platform or promotion. Subscriptions auto-renew unless cancelled before the period ends; a trial converts to paid unless cancelled in time. Manage or cancel through the platform where you bought it (App Store or Google Play). Payments are non-refundable except where law or store policy requires otherwise.
- Documented limits: Users must be at least 18 (or legal age in their jurisdiction) under the terms.; Text features process registered phone numbers only.
- GitHub: No official public product repository found as of 2026-12-25; no star count is claimed

## LM Studio

- Maker: Element Labs, Inc. (founded by Yagil Burowski)
- Type: Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs
- Reference: [LM Studio reference](../../agents/lm-studio/README.md) (801 files, 80 skills)
- Pricing snapshot: LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware; Bionic Free: $0/month, local models, offline voice transcription, LM Link up to 5 devices, limited web search; Bionic+: $20/month, US-hosted open-weight cloud models, web search and page extraction, LM Link up to 20 devices
- Documented limits: Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT; Hardware-bound quality and speed: small local models are far weaker than frontier cloud models at tool calling and long-context reasoning
- GitHub: Desktop app is proprietary; official org lmstudio-ai open-source components measured 2026-12-30: lms CLI 5,538 stars, lmstudio-js 1,832, mlx-engine 1,218, lmstudio-python 899, all MIT

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
