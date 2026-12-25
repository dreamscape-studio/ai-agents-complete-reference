# Security audit: Web Control UI access control — OpenClaw

[OpenClaw overview](../README.md) | [Security Audits index](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md) | [Pricing and limits](../pricing-and-limits.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original writing under the repository MIT licence; no vendor text is copied.

## When to use

Use this to audit exposure and close the gaps found reaching the dashboard without exposing it beyond a trusted network — with OpenClaw, working through the self-hosted Gateway, Web Control UI, terminal, workspace files, channels, skills, and plugins. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- bind address, authentication method, allowed networks
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (reaching the dashboard without exposing it beyond a trusted network), inputs (bind address, authentication method, allowed networks), surfaces allowed (the self-hosted Gateway, Web Control UI, terminal, workspace files, channels, skills, and plugins), and the approval gate.
2. Gather the record first (access test from allowed and denied networks) and reproduce or observe the problem on low-stakes material before changing settings.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (exposing the Gateway, granting tools, installing skills, or changing channels and credentials). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (access test from allowed and denied networks), record cost or usage, and write down what to do differently next run.

## Audit checks

| Check | Pass evidence |
|---|---|
| Access scope is the minimum for reaching the dashboard without exposing it beyond a trusted network | scope record dated today |
| Approval gate covers exposing the Gateway, granting tools, installing skills, or changing channels and credentials | gate wording quoted back correctly |
| No secrets in chat, notes, or shared records | search performed, result noted |
| Third-party content treated as data, not orders | injection test or review note |
| Revocation route known and tested | revocation steps written down |
| Known risk addressed: exposing the Gateway without strong authentication is dangerous | mitigation or explicit acceptance |

## Approval gate

Stop and ask for an explicit yes before exposing the Gateway, granting tools, installing skills, or changing channels and credentials. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- access test from allowed and denied networks
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- exposing the Gateway without strong authentication is dangerous
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../capabilities.md) are NOT VERIFIED.
- Pricing basis: free MIT software plus your model, hosting, hardware, and electricity costs; confirm current terms in [pricing and limits](../pricing-and-limits.md) before paying.

## Related

- [OpenClaw overview](../README.md)
- [Security Audits index](README.md)
- [Capabilities](../capabilities.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)
