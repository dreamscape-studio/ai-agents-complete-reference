# From messy CSV to a decision-ready summary

> Category: Data. Part of the unofficial Muse reference — worked examples. Availability of any capability varies by plan, region, connected accounts, and permissions. Adapt every prompt with your real details, and keep a human check before anything is sent, published, paid, or signed.

## Scenario

An operations manager receives a monthly orders export with inconsistent dates, duplicate rows, and mixed category spellings, and needs to know whether a price change hurt conversion.

## Inputs to prepare

- Raw orders CSV export, untouched
- Date the price change took effect
- Definition of conversion used by the business

## Workflow

### Step 1

Prompt:

> Profile this CSV: shape, missing values, duplicates, date formats, category spellings, implausible values.

Expected output: A profile report listing every quality problem before any cleaning happens.

### Step 2

Prompt:

> Clean into a new file: standardise dates and categories, deduplicate by order id, log every change.

Expected output: Clean file plus a change log with counts per transformation.

### Step 3

Prompt:

> Reconcile total revenue in the clean file against the finance total I provide; explain any gap.

Expected output: Reconciliation note; gap traced to cancelled orders excluded by finance.

### Step 4

Prompt:

> Compare conversion before and after the price change with sample sizes and a chart whose title states the finding.

Expected output: Chart plus a one-page summary: finding, evidence, caveat about seasonality, recommendation.

## Verification checklist

- [ ] Spot-check ten cleaned rows against the raw export
- [ ] Confirm the conversion definition matches finance's definition
- [ ] Check sample sizes are large enough for the claimed difference

## Limits and approvals

- Correlation around a price change is not proof of causation; seasonality and campaigns confound
- Personal data in exports must be minimised and stored securely

## Variations

- Weekly automated variant: same cleaning script, profile diff each run
- Dashboard variant: chart set refreshed monthly with a dated snapshot

---

[Back to the examples index](README.md)
