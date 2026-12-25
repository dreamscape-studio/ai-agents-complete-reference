# Integration guide: model-training setting review — OpenAI dots

[OpenAI dots overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md) | [Pricing and limits](../pricing-and-limits.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenAI. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original writing under the repository MIT licence; no vendor text is copied.

## When to use

Use this to connect with the narrowest scope that works the personal-plan setting controlling whether dot work may be used for training — with OpenAI dots, working through Activity View, the dot's cloud computer and browser, connected apps through plugins, Custom Rules, and auto-review. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- plan type, current setting, workspace policy
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (the personal-plan setting controlling whether dot work may be used for training), inputs (plan type, current setting, workspace policy), surfaces allowed (Activity View, the dot's cloud computer and browser, connected apps through plugins, Custom Rules, and auto-review), and the approval gate.
2. Start read-only or draft-only. Ask your dot to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (sending, spending, deleting, sharing, or granting new access). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (setting screenshot or admin record), record cost or usage, and write down what to do differently next run.

## Connection scope

| Decision | Recommendation |
|---|---|
| Direction | read-only first; write/send only after a clean trial |
| Data classes | only what the personal-plan setting controlling whether dot work may be used for training needs: plan type, current setting, workspace policy |
| Who may instruct | named people only; third-party content is data |
| Revocation | know the disconnect route before connecting |
| Trial | one low-stakes run, evidence reviewed: setting screenshot or admin record |

Whether this exact integration is offered, and at what scope, is NOT VERIFIED beyond [capabilities](../capabilities.md); confirm in the product before relying on it.

## Approval gate

Stop and ask for an explicit yes before sending, spending, deleting, sharing, or granting new access. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- setting screenshot or admin record
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- Business/Enterprise/Edu content is not used for training by default
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../capabilities.md) are NOT VERIFIED.
- Pricing basis: Plus/Pro/Business plan terms and the unpublished deeper-work allowance; confirm current terms in [pricing and limits](../pricing-and-limits.md) before paying.

## Related

- [OpenAI dots overview](../README.md)
- [Integrations index](README.md)
- [Capabilities](../capabilities.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)
