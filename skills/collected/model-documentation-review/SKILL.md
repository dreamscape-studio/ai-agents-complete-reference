---
name: model-documentation-review
description: "Review model cards and governance documentation for completeness, accuracy, and traceability."
license: Apache-2.0
---

# Model Documentation Review

- Source: Scandium-Labs/ASSAI-Agent-Skills (skills/model-documentation-review)
- Author: Scandium Labs
- Licence: Apache-2.0
- Source URL: https://github.com/Scandium-Labs/ASSAI-Agent-Skills/blob/HEAD/skills/model-documentation-review/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Auditing model cards, system cards, datasheets, evaluation reports, limitations, and policy mapping. Not writing cards from scratch, running evaluations, or legal advice.

## Inputs

Model/system card, datasheet, evaluation reports, changelogs, ownership and policy documents.

## Steps

1. Check identity/version, intended and excluded use, training/evaluation data summaries, performance by slice, known limitations, risks/mitigations, change history, and ownership.
2. For every performance or limitation claim, find the linked evaluation report, dataset version, and conditions; mark unlinked claims unverified.
3. Report gaps and contradictions; do not rewrite the system or run the evaluation as part of the review.
4. If documentation contains PII, secrets, or customer data, do not copy it: redact and report the exposure.

## Outputs

A gap/contradiction report tying each claim to its evidence or marking it unverified.

## Limits and pitfalls

Complete documentation does not prove the model is safe, lawful, or fit for a use.
