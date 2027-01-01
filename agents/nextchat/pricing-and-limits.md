# NextChat — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with NextChat or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Pricing snapshot, 2027-01-01

- Open-source self-deployment: $0 software cost under MIT — you pay for hosting (for example Vercel/Docker) and your own provider API usage
- Vendor hosted service at nextchat.club: pay-as-you-go positioning per the repo description; exact prices NOT VERIFIED, not claimed here
- Desktop, PWA and iOS clients: availability confirmed from the README; any paid tiers NOT VERIFIED
- Enterprise edition (branding, admin panel, private deployment): contact the vendor; pricing NOT VERIFIED

Prices are a dated snapshot from official/public sources; confirm at checkout or on the official site before paying. NOT VERIFIED where marked.

## Documented limits

- DO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment
- Release cadence is a risk in itself: no tagged release since 2025-07-29 while main keeps changing, so pinning to a release and tracking main are both maintenance burdens
- Access control is a shared access code, not per-user accounts; anyone with the code can spend your API keys
- Your API keys sit in deployment environment variables; a leaked deployment or fork can expose provider billing
- Hosted SaaS and enterprise pricing are NOT VERIFIED from official text checked 2027-01-01; do not quote prices without checking

## Cost discipline

- Decide your monthly ceiling before heavy use, not after the bill.
- Test with low-stakes tasks while you learn what NextChat actually costs you in money, time and corrections.
- Re-check pricing monthly; agent pricing changes quietly and often.
