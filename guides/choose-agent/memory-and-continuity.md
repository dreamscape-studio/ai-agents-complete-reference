# Choosing an agent for: Memory and continuity

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-02 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 57 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Personal.ai](../../agents/personal-ai/README.md) | Identity-bound AI memory and personal-intelligence platform: a personal model trained on your own messages and documents, now positioned mainly as MODEL-4 infrastructure for telecom operators | Official pricing page published no consumer plans or prices in the latest available copy (crawled 2026-12-17; live status NOT VERIFIED on 2026-12-31); MODEL-4 pricing is sales-led and current terms are NOT VERIFIED | No transparent self-serve pricing: the official pricing page publishes no consumer plans; buying is sales-led |
| 2 | [Letta](../../agents/letta/README.md) | Stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted | Free: $0/month, up to 3 stateful agents, 5 MiB per memory repository, bring your own API keys or coding plan, credits purchasable (official docs pricing, checked 2026-12-30) | Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly) |
| 3 | [Bee](../../agents/bee/README.md) | Wearable personal AI (Frontier wristband/clip and Eclipse phone attachment) that transcribes conversations in real time and builds searchable memory, summaries, insights and to-dos | Bee Basic: free with device — conversation summaries, 14 days of history | Recording-consent law is your responsibility; bystanders may not notice the LED in two-party-consent jurisdictions |
| 4 | [Ask Proxy](../../agents/ask-proxy/README.md) | Hosted SMS/text personal agent; personal and work versions | Personal: $29/month billed annually ($348/year), unlimited texting and proactive support (checked 2026-12-29) | Texting-first surface: rich documents, code and long-form work need another channel |
| 5 | [Folk](../../agents/folk/README.md) | Hosted messaging-native personal agent with characters, memory, skills, and a private cloud computer / sandbox per account (some accounts, per privacy policy) | Free: no card, subscription, or trial required to chat with characters, create characters, or play stories; daily usage limits apply and may differ by region (checked 2026-12-29) | Character/chat-first surface: task execution depth beyond chat is NOT VERIFIED |
| 6 | [Pi](../../agents/pi/README.md) | Hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk | Free: $0 on web, iPhone and Android; no paid consumer tier and no in-app purchases found 2026-12-26 | No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work |
| 7 | [Rene](../../agents/rene/README.md) | Hosted messaging personal agent, currently positioned as a personal health/life-planning agent | Free to start, no credit card required (homepage) | Paid pricing, free limits, credits and entitlements are not clearly published on the official website |
| 8 | [Leon](../../agents/leon/README.md) | Open-source, self-hosted personal AI assistant with its own agent loop (MIT) | Leon software: $0, open source under MIT | Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change |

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
