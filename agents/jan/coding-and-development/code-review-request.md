# Jan — Code review request (coding-and-development)

[Jan overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Jan

Jan is open-source local-first desktop AI assistant and model runner (Apache-2.0). This coding-and-development guide is written for that shape and ties directly to your anthropic provider setup work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current anthropic provider setup setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS
- Offline applies to local-model use; cloud providers, web search/fetch, downloads and external MCP services send data outside the machine
- Principally single-user desktop; no official mobile or multi-user team edition verified
- Vendor claims are documented claims, not independent tests.
