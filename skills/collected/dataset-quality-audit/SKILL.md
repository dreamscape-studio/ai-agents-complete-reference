---
name: dataset-quality-audit
description: "Audit an AI dataset's provenance, rights, quality, leakage, bias, and documentation before use."
license: Apache-2.0
---

# Dataset Quality Audit

- Source: Scandium-Labs/ASSAI-Agent-Skills (skills/dataset-quality-audit)
- Author: Scandium Labs
- Licence: Apache-2.0
- Source URL: https://github.com/Scandium-Labs/ASSAI-Agent-Skills/blob/HEAD/skills/dataset-quality-audit/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Reviewing dataset provenance, quality, bias, leakage, or documentation before training, fine-tuning, evaluation, or release. Not data cleaning/hosting or model testing.

## Inputs

Dataset name/version/hash/owner, samples, manifests, schemas, lineage logs, split definitions, and rights records.

## Steps

1. Establish lineage: where data came from, who has rights to use it, and every transformation applied.
2. Check duplicates, missingness, label quality, representativeness, and bias by relevant slices.
3. Check train/eval leakage and benchmark contamination with id/hash joins and near-duplicate checks; if eval data leaked into training, report the path and pause evaluation use.
4. Sample for PII/secrets and review redaction; never copy PII or secrets into the report — use references and hashes, and require redaction/rotation on exposure.
5. Review documentation against a datasheet/policy and state what a sample cannot establish.

## Outputs

An audit report separating verified provenance/quality from remaining uncertainty.

## Limits and pitfalls

A clean sample does not prove the whole dataset is clean, lawful, or uncontaminated.
