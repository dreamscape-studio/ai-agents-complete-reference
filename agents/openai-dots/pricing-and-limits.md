# OpenAI dots — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | **Pricing and limits** | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with OpenAI. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. OpenAI writes the product name in lowercase: dots; one agent is a dot.


Checked 2026-12-25 against OpenAI's announcement updates, the Help Center,
and the ChatGPT pricing page. Prices are a dated snapshot in USD; confirm on
the official pricing page or at checkout. Regional pricing and taxes are
NOT VERIFIED here.

## Availability timeline (documented)

- 2026-09-29: rollout begins to Pro and Business Premium in eligible markets
  (EEA, Switzerland, and UK excluded for Pro at launch); Enterprise including
  Edu and Healthcare as admin-enabled beta. First dot included at no extra
  cost on Pro/Business Premium, with a deeper-work allowance and extended
  limits for the first month.
- 2026-11-03: GPT-6.1 Terra added to the model family powering dots.
- 2026-12-02: expansion to Plus worldwide and to EEA/UK/Switzerland across
  plans (per OpenAI's December announcement as reported and reflected in the
  Help Center); dots enabled by default on Enterprise.
- 2026-12-14 update: available globally on Plus, Pro, and all Business plans
  including EEA/UK/Switzerland; on by default in Enterprise workspaces.

Rollout is gradual: an eligible account may not see its dot yet. Plus/Pro
require age 18+ in supported regions. Business Standard/Premium depend on
region and workspace eligibility; each member can create one personal dot.
Enterprise/Edu/Healthcare depend on workspace settings and role; UAE data or
inference residency workspaces are excluded.

## Plan prices that include a dot (official pricing page snapshot)

| Plan | Price (USD) | Dot terms documented |
|---|---|---|
| ChatGPT Plus | $20/month | One dot included; temporarily raised daily work limit that may go down; at the limit you can still chat but it cannot start new tasks until reset |
| ChatGPT Pro | From $100/month (higher usage tiers exist; exact tier prices NOT VERIFIED from fetched official text) | Dot included; deeper-work allowance; texting beta limited to some Pro users in US/Canada/Mexico |
| ChatGPT Business Standard seat | $20/month billed annually, $25 monthly | One personal dot per member, subject to usage limits |
| ChatGPT Business Premium seat | $100/month billed annually, $125 monthly | Dot included, subject to usage limits |
| ChatGPT Enterprise / Edu / Healthcare | Custom pricing | No fee for the dot through 2027-01-13; billing for enabled dots begins 2027-01-14 at flat rates mapped to work type; exact rates NOT VERIFIED — ask your account representative |

Free and Go plans do not include dots per the Help Center plan list checked
here. There is no separate self-serve price for the first dot on Plus, Pro,
or Business; future extra dots or scaled output (speed/monthly work) were
announced as planned, with pricing NOT VERIFIED.

## How usage counts

- Conversations with your dot do not count toward ChatGPT usage limits.
- Tasks your dot starts in ChatGPT Work or Codex count toward those tools'
  limits, on Plus explicitly and in Enterprise billed separately at standard
  rates.
- Deeper/background work has its own allowance; OpenAI does not publish exact
  numeric quotas in the sources checked. Any specific number you see
  elsewhere is NOT VERIFIED.
- Temporarily extended/raised limits may be reduced later; do not build a
  workflow that only works at the temporary ceiling.

## Hard limits worth knowing

- One personal dot per member today (Business/Enterprise wording); teams of
  dots are a stated future direction.
- The dot cannot initiate calls to you at launch; business-calling is a
  small-group test with an opt-out page.
- Some steps always stay with you: changing a password, transferring money
  between financial accounts. Purchases require approval; permanent deletion,
  installing/running software from an unrecognized source, and granting new
  security-sensitive access require confirmation each time.
- Mobile web is not supported. Meeting notes are limited-rollout
  Business/Enterprise on macOS. Texting is limited beta (see channels page).

## Pricing snapshot (data file)

Dated snapshot lines recorded in `data/agents.json`, checked 2026-12-29; confirm on the official pricing page before paying.

- Dots are not sold standalone; one dot is included with ChatGPT Plus at $20/month billed monthly, 18+ in supported regions, rollout may not have reached every eligible account (checked 2026-12-29)
- Included with ChatGPT Pro: $100/month (Pro 100), $200/month (Pro 200), $500/month (Pro 500), billed monthly
- ChatGPT Business Standard: $20/seat/month billed annually or $25/seat/month monthly; Business Premium: $100/seat/month billed annually or $125/seat/month monthly
- Enterprise custom-priced; no dot fee through 2027-01-13, billing for enabled dots begins 2027-01-14; those rates are NOT VERIFIED (unpublished)
- Free and Go plans do not include dots
