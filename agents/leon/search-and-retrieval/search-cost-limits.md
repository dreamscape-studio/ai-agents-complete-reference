# Leon — Search cost limits (search-and-retrieval)

[Leon overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Leon

Leon is open-source, self-hosted personal AI assistant with its own agent loop (MIT). This search-and-retrieval guide is written for that shape and ties directly to your concurrent tool call planning work: use the documented surface, not a demo. Checked 2026-12-31; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current concurrent tool call planning setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Set a time box before searching.
2. Count correction cost, not just search time.
3. Escalate to a human expert when stakes justify it.
4. Record what the search cost and returned.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change.

## Evidence of done

- The search cost limits artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change
- New 2.0 documentation is still being written; older guides mostly describe the previous version
- The Windows installer is currently unsigned and may trigger warnings
- Vendor claims are documented claims, not independent tests.
