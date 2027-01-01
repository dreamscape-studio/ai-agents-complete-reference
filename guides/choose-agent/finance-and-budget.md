# Choosing an agent for: Personal finance and budgeting

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-01 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 54 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Open Interpreter](../../agents/open-interpreter/README.md) | Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app | Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees | Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals |
| 2 | [Boski](../../agents/boski/README.md) | Hosted consumer personal agent, messaging-first, focused on money-saving errands and shopping | Free: free usage allowance that refills each week; exact allowance unpublished in sources checked | Very new company/product with a major pivot/relaunch in October 2026; independent evidence is thin |
| 3 | [Caddy](../../agents/caddy/README.md) | Hosted messaging assistant; optional iOS/Android management apps | Free to use in public beta (checked 2026-12-29) | Public-beta reliability: verify calendar changes, drafts and bookings before trusting them |
| 4 | [Genspark](../../agents/genspark/README.md) | General-purpose AI workspace / multi-agent productivity platform | Free: $0 — 100 credits/day up to a lifetime free-credit allowance, 1 GB AI Drive, limited models/agents, Speakly 4,000 words/week | Credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply |
| 5 | [OpenAI dots](../../agents/openai-dots/README.md) | Hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser | Dots are not sold standalone; one dot is included with ChatGPT Plus at $20/month billed monthly, 18+ in supported regions, rollout may not have reached every eligible account (checked 2026-12-29) | Dots can still make mistakes; OpenAI itself says to review consequential work |
| 6 | [Aider](../../agents/aider/README.md) | Open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM | Snapshot checked 2026-12-28: Aider itself is free open-source software under Apache-2.0, with no Aider subscription or seat price found on its official site | A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings |
| 7 | [Delphi](../../agents/delphi/README.md) | Hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice | Free: $0; 1M training words, network chat/voice, Discover, Insights, 40+ languages | Primarily an audience-facing representation of a person, not a general task-performing personal assistant |
| 8 | [Grok Bot](../../agents/grok-bot/README.md) | Closed cloud agent product: named Bots on a persistent shared cloud computer | No standalone price; bundled into The X Subscription | No free or Plus access to Grok Bot |

## One-week trial plan

1. Pick the top two agents above and run the same five real tasks on both.
2. Score each task: completed without help, needed correction, or failed.
3. Check the approval gates: nothing sends, pays, or publishes without you.
4. Export or delete your data once, before you depend on the agent.
5. Keep the winner only if its documented limits fit your weekly volume.

## Red flags for this use case

- Pricing with no dated source, or limits described only as "unlimited".
- No data export or deletion path you can test yourself.
- Actions on your accounts with no approval step you control.
