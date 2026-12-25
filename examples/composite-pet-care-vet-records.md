# Composite workflow: Coordinate pet care, vet records and reminders

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Calendar + documents + email + shopping

## Scenario

A pet's vaccinations, medication, feeding, grooming and vet visits are scattered across paper cards, messages and memory, and a sitter needs one reliable brief.

## Inputs to prepare

- Pet profile: species, age, weight, microchip and vet contact as recorded on official documents.
- Vaccination and treatment records, current medication with dose and timing.
- Sitter dates, feeding routine, allergies and emergency instructions.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Build one pet record from vet documents, separating confirmed facts from owner notes.
2. Create a care calendar for medication, vaccinations, grooming and check-ups with advance reminders.
3. Draft a sitter brief covering feeding, walks, medication, vet and emergency contact.
4. Compare food or medication refill options on total cost and delivery date before any order.
5. After a vet visit, file the invoice and notes and update the next-due dates.
6. Review the record quarterly for expired items and missing documents.

## Approvals

Approving the sitter brief, any purchase, and sharing health records with a sitter or clinic. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Record conflicts with memory:** trust the dated vet document and flag the discrepancy for confirmation.
- **Medication dose is unclear:** stop and ask the vet; never infer a dose.
- **Refill would arrive late:** escalate early with local pickup options instead of silently ordering.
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
