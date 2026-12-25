# Simular Sai — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | **Channels and integrations** | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Inc. or Sai. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Vendor benchmark and efficiency figures are labelled vendor-reported.

## Where Sai lives

- **Web app**: [sai.simular.ai](https://sai.simular.ai/) — dispatch tasks, review task cards, watch VM View, clear the approval queue.
- **Phone approvals/results**: iMessage, SMS or Telegram (documented on the pricing/product pages). Exact setup steps and regional SMS availability: NOT VERIFIED.
- **Your own device (BYOD)**: install the Sai Agent on macOS or Windows (including a Mac mini), sign in, grant permissions; Sai works only while the agent runs and the machine is awake. macOS work requires BYOD — cloud computers are Windows or Linux.
- **Cloud computers**: dedicated Windows/Linux machines hosted by Simular; isolated desktops, sessions and accounts per machine.

## Integration routes, in order of preference

1. **Abilities → Tools**: one-click connections to integrated tools. Catalogue contents NOT VERIFIED — check inside the app before planning around a named tool.
2. **GUI operation**: the fallback that defines Sai — any app/portal you can click, including no-API and legacy Windows software, supplier portals with no export, and admin consoles.
3. **Skills**: upload reusable instructions so every run follows your format/rules without re-briefing; shareable across a team.
4. **Sai API (developers)**: REST at `api.simular.ai`, Python SDK (`pip install sai-sdk`), TypeScript SDK, and MCP server `@simular-ai/sai-mcp` for coding agents such as Claude Code, Codex and Cursor. Same plans/credits as Sai. Free accounts verify a phone number before the first API key (documented).
5. **Enterprise**: Windows 365 for Agents, Entra-joined/Intune-managed claims, SSO/RBAC/SOC 2, custom integrations, SLA — Enterprise plan only, details NOT VERIFIED.

## Named examples in official material

Apollo, Sales Navigator, CRMs generally, QuickBooks, Slack, Gmail, Granola, Linear, Asana and ERP systems appear as worked examples. An example in marketing copy is not a guaranteed native integration; most are reachable through the GUI regardless. Verify inside Abilities → Tools before promising a client a connector.

## Channel discipline

- Approvals by phone are for approve/reject decisions; do detailed artifact review in the web app.
- Keep one machine per trust zone (personal vs pipeline vs finance) so sessions never mix.
- API keys are shown once at creation (documented for the platform); store them in a secrets manager, never in prompts or Skills.
