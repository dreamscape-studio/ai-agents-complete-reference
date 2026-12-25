# Failure mode: restaurant booking approval gate — Pally

[Pally overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md) | [Pricing and limits](../pricing-and-limits.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Official sources win on conflict. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original writing under the repository MIT licence; no vendor text is copied.

## When to use

Use this to recognise, contain, and recover from this failure table booked only after party, time, and terms are approved — with Pally, working through existing messaging apps (WhatsApp, iMessage, Telegram, RCS/SMS), outbound calls, its own phone number and email, connected work tools, and the optional Cloud Mac. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- restaurant, party, times, fallbacks
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (table booked only after party, time, and terms are approved), inputs (restaurant, party, times, fallbacks), surfaces allowed (existing messaging apps (WhatsApp, iMessage, Telegram, RCS/SMS), outbound calls, its own phone number and email, connected work tools, and the optional Cloud Mac), and the approval gate.
2. Gather the record first (confirmation details returned) and reproduce or observe the problem on low-stakes material before changing settings.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (paying, booking, cancelling, calling, or sending anything in your name). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (confirmation details returned), record cost or usage, and write down what to do differently next run.

## Failure anatomy

| Stage | What you observe | What to do |
|---|---|---|
| Early signal | output drifts from table booked only after party, time, and terms are approved or evidence thins | pause widening scope; inspect the record |
| Failure | wrong, missing, or unauthorised effect | stop the run; preserve evidence before fixing |
| Containment | affected people, money, or records identified | notify affected parties yourself; revoke access if needed |
| Recovery | corrected result with confirmation details returned | re-run small, review, then resume |
| Prevention | rule, gate, or input changed | write the change where the next run will see it |

## Approval gate

Stop and ask for an explicit yes before paying, booking, cancelling, calling, or sending anything in your name. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- confirmation details returned
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- booking terms and cancellation policy vary
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../capabilities.md) are NOT VERIFIED.
- Pricing basis: the free core, the $95/month Cloud Mac add-on, and the unpublished numerical usage limit; confirm current terms in [pricing and limits](../pricing-and-limits.md) before paying.

## Related

- [Pally overview](../README.md)
- [Failure Modes index](README.md)
- [Capabilities](../capabilities.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)
