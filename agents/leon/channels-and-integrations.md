# Leon — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Leon or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Open-source, self-hosted personal AI assistant with its own agent loop (MIT). Official links are in [sources.md](sources.md).

## Documented surface

- Continuous agent loop that acts, observes tool results, checks outcomes and recovers from failures
- Tool execution in isolated workers, including concurrent independent calls
- Progressive context management: relevant tool guidance loaded per task, large outputs kept in artifacts, older exchanges compacted
- Multi-layer, profile-isolated memory: temporary context, persistent facts and preferences, daily summaries, recent discussion
- Native skills with explicit actions and agent skills for flexible tasks, one tool system
- Local or remote models; the owner chooses connected models and services
- Desktop downloads for macOS (Apple silicon), Windows x64 and Linux x64/ARM64; source install with Node.js 24+ and pnpm
- Aurora component library for interactive charts, forms and visual answers
- Vibes ambient scenes following season, time of day and weather
- In-development introspection/diary and pulse mechanisms for reflection and proactive pending-task review (official Road to 2.0 post)

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for Leon; confirm on official pages before relying on it.
- Keep an export of your data outside Leon so leaving stays possible.
