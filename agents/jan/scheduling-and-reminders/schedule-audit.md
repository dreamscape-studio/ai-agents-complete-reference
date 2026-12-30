# Jan — Schedule audit (scheduling-and-reminders)

[Jan overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Jan

Jan is open-source local-first desktop AI assistant and model runner (Apache-2.0). This scheduling-and-reminders guide is written for that shape and ties directly to your built in web search workflow work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current built in web search workflow setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every active schedule with owner and last firing.
2. Delete schedules that changed nothing last month.
3. Check timezone, recurrence and end conditions on the rest.
4. Record the audit date and schedule the next one.
5. Apply this with Jan to your built in web search workflow work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS.

## Evidence of done

- The schedule audit artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS
- Offline applies to local-model use; cloud providers, web search/fetch, downloads and external MCP services send data outside the machine
- Principally single-user desktop; no official mobile or multi-user team edition verified
- Vendor claims are documented claims, not independent tests.
