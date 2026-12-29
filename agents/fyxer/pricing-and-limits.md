# Fyxer — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | **Pricing and limits** | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Fyxer or Fyxer AI Limited. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording, MIT licence; product names belong to their owners.


Prices below were read from the official pricing page on 2026-12-25, in USD, per paid member per month. Viewers (signed-in, read-only) cost nothing. Confirm at checkout; offers change.

| Plan | Monthly billing | Annual billing (per month) | Credits/month | Key inclusions |
|---|---:|---:|---:|---|
| Free | $0 | $0 | 400 personal | Daily dashboard briefing, weekly email briefing, audio meeting notes, 3 personal Spaces, follow-ups in daily briefing; no drafting, no sorting |
| Pro | $49 | $37 | 3,000 per paid member after launch offer | Drafts in your tone, automatic labelling, video recording, continuously refreshed follow-ups, unlimited personal Spaces, 3 shared Spaces/seat, Flows, daily email briefing |
| Team | $99 | $64 | 6,000 per paid member, pooled | All Pro plus unlimited shared Spaces, assignable shared follow-ups, organisation profile, team reporting/controls, MCP |
| Enterprise | Speak to sales | Annual contract | Agreed (table illustrates 9,000/member) | Private cloud/dedicated tenancy, full API, SCIM, audit logs, SSO, regional storage (EU/UK/US), HIPAA/DPA/custom terms, dedicated support |

## Trial and launch offer
Every sign-up starts with a 7-day Team trial (unlimited pooled credits during trial per the FAQ), then moves to Free unless you choose to pay. Some official marketing pages mention a 14-day trial; the pricing page says 7 days — treat 7 days as authoritative and 14-day mentions as NOT VERIFIED/stale. Launch offer on the pricing page: unlimited credits for the first 3 months on Pro/Team, then the monthly allowances above. Whether the offer applies to your account is NOT VERIFIED until checkout.

## What actions cost (credits)
| Action | Credits |
|---|---:|
| Inbox sorting | 0.2 per labelled email (5 per credit), including historical sorting |
| Meeting recording | 1 per recorded minute (60/hour), audio or video |
| Chat message | 20 per user message with completed response, any surface |
| Flow run | 5 per run |
| Imported/uploaded recording | 30 per hour |
| Document analysis | 30 per attachment/document asked about |
| Deep research ask | 175 per long-form question |
| Profile rebuild on request | 650 per full re-sweep (first build included) |

Worked examples from the pricing page: Free 400 credits is about 20 chat messages or 6 hours 40 minutes of recording. Pro 3,000 could be 5,000 sorted emails + 25 recording hours + 25 chat messages.

## When credits run out
Free: metered actions pause until renewal. Pro/Team: Fyxer says it notifies at 80% and 100%; sorting pauses first while recording continues, and they discuss the right plan. Unused-credit rollover, overage prices, and top-up packs are NOT VERIFIED from fetched official pages — do not assume rollover.

## Seat definition and billing notes
A seat is one paid member however many inboxes/calendars they connect. Plan/billing changes are made in Dashboard, Admin settings, Billing. Legacy plans may remain for existing customers. No minimum seats to start; Fyxer suggests talking to sales at 10+ members for volume pricing. Taxes, currency conversion, and refund terms are NOT VERIFIED here.

## Pricing snapshot (data file)

Dated snapshot lines recorded in `data/agents.json`, checked 2026-12-29; confirm on the official pricing page before paying.

- Free: $0, 400 credits/month, 3 personal Spaces; metered actions pause when credits run out (checked 2026-12-29)
- Pro: $49/person/month monthly billing, or $37/person/month billed annually; 3,000 credits per paid member/month after launch offer
- Team: $99/person/month monthly billing, or $64/person/month billed annually; 6,000 pooled credits per paid member/month
- Enterprise: annual contract, custom pricing; credits agreed in contract
- New sign-ups get a 7-day Team trial with unlimited pooled credits, then move to Free unless a paid plan is chosen
