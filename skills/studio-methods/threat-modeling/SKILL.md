---
license: MIT
name: threat-modeling
description: "Threats before building: assets, trust boundaries, attack paths, controls ranked by risk."
---

# Threat Modeling

Original wording of an idea adopted from danielmiessler/LifeOS (ThreatModel) (MIT): https://github.com/danielmiessler/LifeOS
No third-party text copied; attribution kept per licence.

## When to use
Threats before building: assets, trust boundaries, attack paths, controls ranked by risk.

## Steps
1. List assets: data, permissions, money, reputation, availability.
2. Draw trust boundaries where data crosses.
3. Per boundary: spoofing, tampering, repudiation, disclosure, denial, escalation.
4. Rate damage/likelihood; one control per high threat.
5. Controls become lasting tests or automated checks.

## Output
Model with boundaries, controls, tests.

## Limits
- Without implemented controls, a list of fears.
- Source and licence: danielmiessler/LifeOS (ThreatModel) — MIT — https://github.com/danielmiessler/LifeOS (idea adopted, wording original).
