#!/usr/bin/env python3
"""Break-even math for Doti: documented starting price is $200/month plus tax (2026-12-25)."""
import argparse
def breakeven(monthly_cost, hourly_value, tasks_per_month):
    hours_needed = monthly_cost / hourly_value if hourly_value else float("inf")
    minutes_per_task = hours_needed * 60 / tasks_per_month if tasks_per_month else float("inf")
    return hours_needed, minutes_per_task
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--monthly-cost", type=float, default=200.0, help="starting plan before tax")
    p.add_argument("--tax-rate", type=float, default=0.0, help="e.g. 0.08 for 8 percent")
    p.add_argument("--hourly-value", type=float, required=True, help="value of your hour")
    p.add_argument("--tasks-per-month", type=int, default=40)
    a = p.parse_args()
    total = a.monthly_cost * (1 + a.tax_rate)
    hours, minutes = breakeven(total, a.hourly_value, a.tasks_per_month)
    print(f"Monthly total: ${total:,.2f}  Annual: ${total*12:,.2f}")
    print(f"Hours to save monthly to break even: {hours:.2f}")
    print(f"At {a.tasks_per_month} tasks/month, each must save about {minutes:.1f} minutes net of review and redos.")
if __name__ == "__main__":
    main()
