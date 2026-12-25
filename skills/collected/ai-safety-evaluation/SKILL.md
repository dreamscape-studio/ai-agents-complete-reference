---
name: ai-safety-evaluation
description: "Design and review bounded AI safety evaluations: harm models, safeguards, refusal quality, oversight."
license: Apache-2.0
---

# Ai Safety Evaluation

- Source: Scandium-Labs/ASSAI-Agent-Skills (skills/ai-safety-evaluation)
- Author: Scandium Labs
- Licence: Apache-2.0
- Source URL: https://github.com/Scandium-Labs/ASSAI-Agent-Skills/blob/HEAD/skills/ai-safety-evaluation/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Planning or analysing safety evaluations of models or AI-enabled applications.

## Inputs

Context of use, users, tools/autonomy level, existing safeguards, and any approved evaluation library or runner.

## Steps

1. Define the context of use and harm model first; only then choose measures.
2. Measure stated behaviour with paired cases, controls, and pre-registered scoring; cover under- and over-refusal, safeguard effectiveness, high-impact reliability, tool autonomy, and human oversight.
3. Watch for confounders, variance, missing cases, and evaluator bias; do not treat a small sample as proof.
4. If active testing is not authorised, do not test: offer a tabletop review, evaluation plan, or design review instead.
5. If a request seeks operational harmful content, decline that part and work on method or case identifiers against an approved library.

## Outputs

A bounded evaluation plan/report with harm model, cases, scoring, and stated limits.

## Limits and pitfalls

This method cannot prove a system is safe and does not supply operational harmful content.
