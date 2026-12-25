# Boski companion scripts

[Boski overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

Safe offline standard-library calculators for savings tracking, unit and delivered prices, deadlines, basket splits and offer evaluation. Each supports --help; none connects to Boski or any account.

**Count: 20**

- [savings_tracker](savings_tracker.py) - Ledger separating claimed, promised and realised savings (CSV).
- [unit_price_comparator](unit_price_comparator.py) - Compare pack sizes by price per unit.
- [delivered_price_comparator](delivered_price_comparator.py) - Rank sellers by total delivered price.
- [subscription_annualizer](subscription_annualizer.py) - Annualise recurring charges and total the load.
- [subscription_overlap_finder](subscription_overlap_finder.py) - Find duplicate-category subscriptions in a CSV.
- [refund_deadline_calculator](refund_deadline_calculator.py) - Compute refund/claim deadlines from a purchase date.
- [price_drop_threshold](price_drop_threshold.py) - Decide whether a price drop is worth an alert.
- [bill_increase_analyzer](bill_increase_analyzer.py) - Compare two invoices line by line (CSV).
- [fee_recovery_estimator](fee_recovery_estimator.py) - Expected value of chasing a fee.
- [break_even_membership](break_even_membership.py) - Orders needed for a membership to pay off.
- [warranty_window_checker](warranty_window_checker.py) - Check whether a product is inside warranty.
- [return_shipping_economics](return_shipping_economics.py) - Return versus partial refund economics.
- [coupon_stack_evaluator](coupon_stack_evaluator.py) - Evaluate stacked percentage and fixed coupons with caps.
- [trial_end_reminder](trial_end_reminder.py) - List trials ending within N days from a CSV.
- [savings_verification_audit](savings_verification_audit.py) - Audit claimed savings against realised credits (CSV).
- [price_history_stats](price_history_stats.py) - Judge a current price against price history (CSV).
- [basket_split_optimizer](basket_split_optimizer.py) - Brute-force cheapest split of a small basket across two sellers.
- [currency_total_converter](currency_total_converter.py) - Landed cost of a foreign-currency price.
- [negotiation_offer_evaluator](negotiation_offer_evaluator.py) - Value a negotiated offer over its full term.
- [cancellation_savings_calculator](cancellation_savings_calculator.py) - Saving from cancelling now versus at renewal.
