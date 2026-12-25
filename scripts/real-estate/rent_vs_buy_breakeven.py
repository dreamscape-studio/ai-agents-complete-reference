#!/usr/bin/env python3
# rent_vs_buy_breakeven.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 rent_vs_buy_breakeven.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Simple rent-versus-buy break-even years.

Usage: python3 rent_vs_buy_breakeven.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    # months until saved rent covers buying costs, net of extra owning cost
    net_saving=a.monthly_rent-a.monthly_owning_extra
    months=a.buying_costs/net_saving if net_saving>0 else float("inf")
    return f"net_monthly_saving_vs_rent: {net_saving:.2f}\nbreak_even_months: {months:.1f}\nbreak_even_years: {months/12:.1f}"


def main():
    p = argparse.ArgumentParser(description='Simple rent-versus-buy break-even years')
    p.add_argument("--monthly-rent", type=float, default=1300, help='Monthly rent')
    p.add_argument("--buying-costs", type=float, default=18000, help='One-off buying costs')
    p.add_argument("--monthly-owning-extra", type=float, default=250, help='Extra monthly owning cost vs rent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
