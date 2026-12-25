# Instinct message pack: Bills and money messages

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Who this is for

Households delegating bills with approval gates.

Replace bracketed parts. Keep approval gates and evidence demands when you adapt the wording.

### Present bill

```text
Present my [provider] bill before paying: amount, period, due date, comparison with last month. Flag jumps over [threshold].
```

### Approve

```text
Approved: pay [provider] exactly [amount] for [period]. Send the confirmation reference.
```

### Dispute

```text
Help me dispute [provider]: charged [amount], correct is [amount] because [reason]. Assemble evidence, draft, show me before sending. Track their reference.
```

### Refund chase

```text
Chase refund from [merchant], order [reference], promised [amount] by [date]. Refund to original method, not store credit. Draft first.
```

### Ceiling

```text
My monthly ceiling is [amount] counting purchases, bills, and fees. Report the running total weekly and warn me at [threshold].
```

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.


---

[Back to message-packs index](../message-packs/README.md) | [Instinct overview](../README.md)
