# Run a multi-agent project in lanes

> Category: Agent teams. Part of the unofficial Muse reference — worked examples. Availability of any capability varies by plan, region, connected accounts, and permissions. Adapt every prompt with your real details, and keep a human check before anything is sent, published, paid, or signed.

## Scenario

An operator splits a software project across several agents with exclusive paths, non-executor review, evidence-based deliveries, and one integration authority.

## Inputs to prepare

- Project goal and repository structure
- Number of agents and their strengths
- Quality gates: tests, review, documentation standards

## Workflow

### Step 1

Prompt:

> Split the project into independent lanes: owner, exclusive paths, deliverable, reviewer who is not the executor.

Expected output: Lane map with no overlapping files and clear interfaces.

### Step 2

Prompt:

> Write the delivery contract: source, tests with evidence, report sections, explicit not-tested list.

Expected output: Contract that makes documentary-only deliveries returnable.

### Step 3

Prompt:

> Audit incoming deliveries: which claims have evidence, which are assertions, what gets rechecked.

Expected output: Gate decisions with reasons recorded.

### Step 4

Prompt:

> Plan integration: merge order, test suite per merge, rollback if a gate goes red.

Expected output: Integration sequence owned by one authority.

## Verification checklist

- [ ] Run the full test suite after each merge, not only at the end
- [ ] Confirm no lane touched another lane's exclusive paths
- [ ] Keep approvals, accounts, and publishing with the human owner

## Limits and approvals

- Agents do not receive payments, credentials, or publishing rights by default
- Gates must never be weakened to pass; a red gate blocks release

## Variations

- Research variant: parallel source gathering with one synthesis owner
- Content variant: drafting lanes with a single editor for voice

---

[Back to the examples index](README.md)
