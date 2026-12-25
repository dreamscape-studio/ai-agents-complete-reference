# Turn a weekly chore into a trusted recipe

> Category: Automation. Part of the unofficial Muse reference — worked examples. Availability of any capability varies by plan, region, connected accounts, and permissions. Adapt every prompt with your real details, and keep a human check before anything is sent, published, paid, or signed.

## Scenario

A team lead automates the Monday status digest: collecting updates, summarising changes, and posting a report, with a human check before it reaches stakeholders.

## Inputs to prepare

- Where updates live: tickets, documents, or messages
- Report format stakeholders expect
- Schedule and audience for the digest

## Workflow

### Step 1

Prompt:

> Design the recipe: trigger, inputs, steps, output, failure behaviour, and the human check point.

Expected output: Recipe document naming owner, inputs, outputs, and what happens on failure.

### Step 2

Prompt:

> Run it manually once with me watching each step; fix anything ambiguous.

Expected output: Proven manual run and a tightened recipe.

### Step 3

Prompt:

> Schedule it weekly with run logging and an alert if a step fails or data is missing.

Expected output: Scheduled automation with logs and failure alerts.

### Step 4

Prompt:

> Review after four runs: accuracy, time saved, edge cases seen, keep or adjust.

Expected output: Review note with measured benefit, not assumed benefit.

## Verification checklist

- [ ] Compare the first automated outputs against hand-made ones
- [ ] Confirm permissions are least-privilege for every connected account
- [ ] Test failure behaviour by simulating missing input

## Limits and approvals

- Automations repeat mistakes at scale; small tests first
- Sending and spending steps keep human approval

## Variations

- Personal variant: weekly file and bill digest for a household
- Support variant: daily ticket theme summary for a product team

---

[Back to the examples index](README.md)
