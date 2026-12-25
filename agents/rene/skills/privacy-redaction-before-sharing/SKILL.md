---
name: privacy-redaction-before-sharing
description: "Privacy Redaction Before Sharing skill."
---

# Privacy Redaction Before Sharing

[Rene overview](../../README.md) | [Skills](../README.md)

Strip health details, addresses, and account references from a plan or summary before it is shared with anyone else.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Strip health details, addresses, and account references from a plan or summary before it is shared with anyone else. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Privacy:** what must never be shared, who receives the output, redaction rules.
- **Health:** categories shared, purpose per category, review date.

## Workflow

1. Identify health, address, and account detail in the material
2. Replace detail with scheduling conclusions
3. Check names, links, and attachments for leakage
4. Share only after a final read of the exact text
5. Share the minimum categories for the stated purpose
6. Record purpose and review date per category
7. Use scheduling conclusions, not raw detail, in messages
8. Revoke categories that stop earning their place

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Redacting the body but leaving the revealing detail in a subject line, filename, or calendar title.
- Sharing every category because setup offered it, long after the purpose changed.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The redacted text plus a note of what was removed and why. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Privacy Redaction Before Sharing: Strip health details, addresses, and account references from a plan or summary before it is shared with anyone else. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): reviewing who and what can reach a shared workspace before a new collaborator joins. The job: Strip health details, addresses, and account references from a plan or summary before it is shared with anyone else.

- **Input — What must never be shared:** the narrow version covering Sam Okafor's items only, widened later if it works.
- **Input — Who receives the output:** the narrow version covering Priya Nair's items only, widened later if it works.
- **Input — Redaction rules:** alert only, no draft or booking, until the first week proves precision.
- **Input — Categories shared:** as written in the brief, with anything missing flagged rather than assumed.

Run: Rene works the method in order — identify health, address, and account detail in the material; then replace detail with scheduling conclusions; then check names, links, and attachments for leakage. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the redacted text plus a note of what was removed and why. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Share only after a final read of the exact text" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of privacy redaction before sharing.
- **Failure:** Redacting the body but leaving the revealing detail in a subject line, filename, or calendar title. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for privacy redaction before sharing, against what must never be shared.
- **Failure:** A sign-in prompt or approval request is actually phishing dressed as the service. **Recovery:** reach the service through its known address/app yourself; never approve a sign-in you did not just initiate; here that means pausing privacy redaction before sharing and confirming what must never be shared with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: the redacted text plus a note of what was removed and why.
- [ ] Inputs actually used were the ones named (what must never be shared; who receives the output; redaction rules) — nothing extra was pulled in.
- [ ] List active connections/sessions in the service itself and match them against your register (for privacy redaction before sharing, against what must never be shared).
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for privacy redaction before sharing, against what must never be shared).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in privacy redaction before sharing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using — in privacy redaction before sharing this protects the redacted text plus a note of what was removed and why.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Skill-specific boundary for privacy redaction before sharing: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents Apple Health categories you choose to share (sleep, steps, workouts, heart rate); [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
