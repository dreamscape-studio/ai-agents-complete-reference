# Leon — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Leon or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Capability | Verify |
|---|---|
| Continuous agent loop that acts, observes tool results, checks outcomes and recovers from failures | Verify with one low-stakes real task and compare against your own records |
| Tool execution in isolated workers, including concurrent independent calls | Check the approval gate before anything sends, spends or deletes |
| Progressive context management: relevant tool guidance loaded per task, large outputs kept in artifacts, older exchanges compacted | Test export and deletion before depending on this |
| Multi-layer, profile-isolated memory: temporary context, persistent facts and preferences, daily summaries, recent discussion | Confirm current limits on the official page; pricing and caps change quietly |
| Native skills with explicit actions and agent skills for flexible tasks, one tool system | Keep secrets and other people's private data out of the first test |
| Local or remote models; the owner chooses connected models and services | Measure time and corrections, not just whether it answered |
| Desktop downloads for macOS (Apple silicon), Windows x64 and Linux x64/ARM64; source install with Node.js 24+ and pnpm | Re-check after updates; documented behaviour can drift |
| Aurora component library for interactive charts, forms and visual answers | Name the evidence that proves it worked before you start |
| Vibes ambient scenes following season, time of day and weather | Try the failure case once: missing input, wrong name, tight deadline |
| In-development introspection/diary and pulse mechanisms for reflection and proactive pending-task review (official Road to 2.0 post) | Save the output where you will find it again, dated |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change
- New 2.0 documentation is still being written; older guides mostly describe the previous version
- The Windows installer is currently unsigned and may trigger warnings
- Running from source needs technical setup: Node.js 24+, pnpm and local troubleshooting
- Remote-model API and hosting costs are the owner's; project benchmark claims are selected-task comparisons, not independent proof
