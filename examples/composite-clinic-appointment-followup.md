# Composite workflow: Organise clinic appointments and follow-up administration

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Calendar + email + documents

## Scenario

Appointments, referrals, results and follow-ups need administrative tracking. This organises logistics only; medical decisions stay with clinicians.

## Inputs to prepare

- Appointment letters, referral details and clinic contacts.
- Questions to ask and documents to bring to each appointment.
- Follow-up intervals the clinic has specified in writing.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Extract date, time, location and preparation instructions from each letter.
2. Add calendar events with travel time and document checklists.
3. Draft administrative messages: rescheduling, records requests, confirmations.
4. Log results received and follow-ups the clinic requested, with dates.
5. Chase missing referrals or results politely with reference numbers.
6. Keep a one-page summary the patient can take to any appointment.

## Approvals

Approving every message to a clinic and sharing records with anyone. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Instructions conflict between letters:** ask the clinic which applies; do not guess preparation.
- **Appointment clashes:** reschedule through official channels, noting new details.
- **Urgent symptoms:** contact medical services directly; administration waits.
- **Any step produces a surprising result:** stop the chain, inspect the
  source data, and resume from the last verified step rather than pushing
  on and compounding the error.

## Verification checklist

- [ ] Outputs checked against the original sources, not just summaries.
- [ ] Totals, dates, names and recipients verified character by character
      where they matter.
- [ ] Approvals recorded for every send, publish, booking or payment.
- [ ] Records saved where you can find them later (confirmations, logs,
      final files), with dates.
- [ ] Follow-up reminders or reviews scheduled, or explicitly not needed.

## Variations

- **Smaller:** run only the first half as a read-only report before
  committing to action steps.
- **Recurring:** turn the verified steps into a scheduled routine with the
  same approval gates, and review the routine monthly.
- **Team version:** assign each step an owner and require evidence at the
  handoff points, as in
  [agent-team review and merge](composite-agent-team-review-merge.md).

See also: [Workflows overview](../docs/05-workflows.md) ·
[Limits and safety](../docs/06-limits-and-safety.md) ·
[Connector guides](../docs/connectors/README.md)
