---
name: red-team
description: Attack your own plan, product, or system the way a motivated adversary would, rank the attack paths by damage and likelihood, and close the worst ones before launch.
license: MIT
---

# Red Team

Original wording of a well-known method; no third-party text copied.

## When to use
- Before a public launch, a security-sensitive release, or publishing anything an adversary could abuse.
- When a plan looks solid to its authors — that is exactly when an outside attack view is missing.
- Not for: routine small changes, or as a substitute for a real penetration test by qualified testers on live systems.

## Steps
1. **Name the target and the prize.** Write what is being attacked and what an attacker gains: data, money, reputation, downtime, free service.
2. **Adopt attacker personas.** At least three: the lazy opportunist, the determined competitor or scammer, and the insider or ex-user who knows the system.
3. **Enumerate attack paths.** For each persona, list concrete ways in: inputs, permissions, defaults, error messages, rate limits, social engineering, supply chain, cost abuse.
4. **Rate each path.** Damage if it works × how likely it is to be tried and to succeed. Mark the top three.
5. **Prove the worst one safely.** Reproduce the top path in a staging or local copy only — never against production or other people's systems without written authorization.
6. **Close and re-check.** Fix the top paths, add a regression test or guard for each, then re-run the attack list to confirm the door is shut.

## Output
Attack report: target and prize, personas, ranked attack paths with damage/likelihood, proof result for the worst path, fixes applied, residual risks accepted explicitly.

## Limits
- A tabletop exercise finds plausible paths, not all paths; absence of findings is not proof of safety.
- Never attack systems you do not own or lack written permission for; keep proofs local or in staging.
