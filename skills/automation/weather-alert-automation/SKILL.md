---
name: weather-alert-automation
description: "Use when alerting on weather conditions that affect plans, travel, or operations."
license: MIT
---

# Weather Alert Automation

## When to use

Weather surprises disrupt outdoor work or events.

## Inputs

- Locations
- Thresholds that matter (rain, wind, heat)
- Alert channel
- Lead time needed

## Steps

1. Define thresholds tied to decisions, not generic forecasts
2. Check official forecast and warning feeds
3. Alert with condition, timing, and affected plan
4. Escalate severe warnings immediately, batch minor ones
5. Log alert accuracy to tune thresholds

## Output

Threshold-based weather alerts tied to plans.

## Quality checks

- Alerts state the decision they affect
- Severe warnings escalate instantly
- Accuracy reviewed and tuned

## Limits

- Official warnings override any automation
- Follow local authorities
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
