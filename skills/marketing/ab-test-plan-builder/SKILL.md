---
name: ab-test-plan-builder
description: "Use to plan an A/B test with hypothesis, sample size, and decision rule."
license: MIT
---

# A/B Test Plan Builder

## When to use

Use to plan an A/B test with hypothesis, sample size, and decision rule.

## Inputs

- Page or email to test
- traffic volume
- conversion baseline
- hypothesis
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Write hypothesis: change, expected effect, and why.
2. Pick one primary metric and guardrail metrics.
3. Estimate sample size and duration from baseline and traffic.
4. Run until sample reached; do not peek and stop early.
5. Document result and decision even if inconclusive.

## Output

An A/B test plan with sample size and decision rule.

## Quality checks

- Hypothesis stated first.
- Sample size precomputed.
- No early stopping.

## Limits

- Never fabricate testimonials, reviews, statistics, scarcity, or results. Every claim must be truthful, substantiated, and compliant with advertising and platform rules in the target market.
- Respect consent and privacy: only market to people who agreed to be contacted, honour opt-outs immediately, and never buy or scrape personal data.
- Disclose advertising, sponsorship, affiliate, and influencer relationships clearly wherever the law or platform requires it.
- Verify current platform policies, ad rules, and search guidelines before launching; they change frequently.
