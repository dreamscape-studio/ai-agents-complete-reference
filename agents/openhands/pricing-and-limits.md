# OpenHands — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-02. Not affiliated with OpenHands or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Pricing snapshot, 2027-01-02

- Open Source (Agent Canvas, self-hosted): $0 software cost under MIT — bring your own model key; model usage is billed by your provider (checked 2027-01-02)
- OpenHands Cloud: free hosted single-user tier with conversation limits (exact cap NOT VERIFIED); sign in with GitHub, GitLab or Bitbucket
- Teams (self-hosted): $500/month for 10 users included, +$50/month per extra seat, 30-day trial, capped at 5,000 sessions/month (pricing page snapshot, checked 2027-01-02)
- Enterprise (self-hosted): custom pricing, unlimited seats and sessions, support agreement; no public price claimed here

Prices are a dated snapshot from official/public sources; confirm at checkout or on the official site before paying. NOT VERIFIED where marked.

## Documented limits

- Approval caution: the agent runs code and shell commands in its sandbox — review diffs and test results before merging, and never give it production credentials
- Free software, paid inference: model calls are billed to your own provider keys, and long autonomous runs can consume large token budgets
- Self-hosting means you own updates, backups, sandbox isolation and key storage; the open tier has no managed safety net
- Licence scope: MIT covers the main repository and SDK; enterprise components carry separate terms — check each repository before redistributing
- Cloud conversation limits and exact session caps are NOT VERIFIED here; confirm on the official pricing page before relying on them

## Cost discipline

- Decide your monthly ceiling before heavy use, not after the bill.
- Test with low-stakes tasks while you learn what OpenHands actually costs you in money, time and corrections.
- Re-check pricing monthly; agent pricing changes quietly and often.
