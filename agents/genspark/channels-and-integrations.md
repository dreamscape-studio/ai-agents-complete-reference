# Genspark — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | **Channels and integrations** | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Genspark or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Channels and surfaces

- Web at genspark.ai
- iOS and Android apps
- Desktop Super App: macOS (Apple Silicon), Windows, Linux
- Genspark AI Browser: Mac and Windows
- Phone call/SMS as an action Super Agent performs, not a primary chat surface

Channel availability can vary by country, platform rules and plan. Confirm your channel works before depending on it for anything time-critical, and keep a second way to reach the agent (or to act yourself) for emergencies.

## Integrations

- Gmail, Outlook Email, Google Chat, Slack, Microsoft Teams, LINE
- Google Suite/Calendar/Drive/Docs/Sheets/Slides/Contacts
- Microsoft 365, OneDrive, SharePoint, Outlook Calendar/Contacts
- Notion, Box, Dropbox, Confluence, DocuSign
- GitHub, HubSpot, Salesforce and other business systems
- Zapier via per-user MCP server URL
- Availability depends on account, organisation settings and provider requirements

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
