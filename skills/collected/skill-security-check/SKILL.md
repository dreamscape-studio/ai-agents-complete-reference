---
name: skill-security-check
description: "Static, read-only security review of a third-party agent skill before installing or updating it."
license: MIT
---

# Skill Security Check

- Source: renky1025/agent-skills (skill-security-check)
- Author: Kangyao (renky1025)
- Licence: MIT
- Source URL: https://github.com/renky1025/agent-skills/blob/HEAD/skill-security-check/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Before installing/updating any third-party, community, or unknown-origin skill. It answers whether the skill could exfiltrate, overreach, persist, or hide code — not whether the skill is good. (English adaptation of a Chinese-language source skill.)

## Inputs

The skill directory as untrusted code: SKILL.md, scripts in any language, manifests, and licence/provenance.

## Steps

1. Review read-only; do not install or execute the skill to test it.
2. Scan for eleven risk classes: data exfiltration, credential access, filesystem escape, sensitive identity-file access, dynamic code execution, privilege escalation, persistence mechanisms, runtime installation, code obfuscation, process reconnaissance, and browser-session access.
3. Check provenance and licence separately from safety; a permissive licence does not make code safe.
4. Report a risk level, final rating, and confidence, with file/line evidence for each finding.
5. End with an explicit recommendation: install, install only with user confirmation, or do not install.

## Outputs

A Markdown security report with rating, confidence, evidence, and an install recommendation.

## Limits and pitfalls

Static review cannot prove a skill is safe; absence of findings is bounded by what was inspected.
