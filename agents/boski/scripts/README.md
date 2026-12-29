# Boski companion scripts

[Boski overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

Safe offline standard-library calculators for savings tracking, unit and delivered prices, deadlines, basket splits and offer evaluation. Each supports --help; none connects to Boski or any account.

**Count: 20**

- [Savings tracker](savings_tracker.py) - Ledger separating claimed, promised and realised savings (CSV).
- [Unit price comparator](unit_price_comparator.py) - Compare pack sizes by price per unit.
- [Delivered price comparator](delivered_price_comparator.py) - Rank sellers by total delivered price.
- [Subscription annualizer](subscription_annualizer.py) - Annualise recurring charges and total the load.
- [Subscription overlap finder](subscription_overlap_finder.py) - Find duplicate-category subscriptions in a CSV.
- [Refund deadline calculator](refund_deadline_calculator.py) - Compute refund/claim deadlines from a purchase date.
- [Price drop threshold](price_drop_threshold.py) - Decide whether a price drop is worth an alert.
- [Bill increase analyzer](bill_increase_analyzer.py) - Compare two invoices line by line (CSV).
- [Fee recovery estimator](fee_recovery_estimator.py) - Expected value of chasing a fee.
- [Break even membership](break_even_membership.py) - Orders needed for a membership to pay off.
- [Warranty window checker](warranty_window_checker.py) - Check whether a product is inside warranty.
- [Return shipping economics](return_shipping_economics.py) - Return versus partial refund economics.
- [Coupon stack evaluator](coupon_stack_evaluator.py) - Evaluate stacked percentage and fixed coupons with caps.
- [Trial end reminder](trial_end_reminder.py) - List trials ending within N days from a CSV.
- [Savings verification audit](savings_verification_audit.py) - Audit claimed savings against realised credits (CSV).
- [Price history stats](price_history_stats.py) - Judge a current price against price history (CSV).
- [Basket split optimizer](basket_split_optimizer.py) - Brute-force cheapest split of a small basket across two sellers.
- [Currency total converter](currency_total_converter.py) - Landed cost of a foreign-currency price.
- [Negotiation offer evaluator](negotiation_offer_evaluator.py) - Value a negotiated offer over its full term.
- [Cancellation savings calculator](cancellation_savings_calculator.py) - Saving from cancelling now versus at renewal.
