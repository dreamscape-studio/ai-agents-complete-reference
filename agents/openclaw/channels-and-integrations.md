# OpenClaw — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | **Channels and integrations** | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenClaw or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Channels and surfaces

- Web dashboard/Control UI
- CLI/TUI
- Discord, Feishu, iMessage, Matrix, Microsoft Teams, Signal, Slack, Telegram, WhatsApp and Zalo named in official getting-started material
- More channels are listed in secondary summaries; completeness per channel is NOT VERIFIED
- Desktop/mobile companion surfaces are documented; check coverage against your installed release

Channel availability can vary by country, platform rules and plan. Confirm your channel works before depending on it for anything time-critical, and keep a second way to reach the agent (or to act yourself) for emergencies.

## Integrations

- Hosted and local model providers
- Browser, shell execution, web search, skills and plugins
- Messaging channels listed above
- Third-party skills through the OpenClaw ecosystem/ClawHub
- Specific services depend on installed skills/plugins and configuration

## Connecting safely

1. Connect one account at a time, starting with the least sensitive (calendar before email, email before payments).
2. Prefer official OAuth/sign-in flows over sharing passwords. Never paste a password or one-time code into a chat.
3. Grant the narrowest scope offered (read-only where it exists) and widen only after a week of correct behaviour.
4. Write down what you connected and when, so revoking access later takes minutes, not archaeology.
5. After connecting, run one harmless task per integration and check the result against the source app.

## If an integration misbehaves

- Disconnect it first, then diagnose; a wrong write is worse than a missed read.
- Check whether the problem is scope, expired authorisation, plan limits, or the third-party service itself.
- Reconnect only after you can explain what went wrong.
