#!/usr/bin/env python3
# rental_yield_net.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 rental_yield_net.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Net rental yield after expenses and vacancy.

Usage: python3 rental_yield_net.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    gross=a.monthly_rent*12; net=gross*(1-a.expense_percent/100)*(1-a.vacancy_percent/100)
    return f"gross_annual_rent: {gross:.2f}\nnet_annual_income: {net:.2f}\nnet_yield_percent: {net/a.price*100:.2f}"


def main():
    p = argparse.ArgumentParser(description='Net rental yield after expenses and vacancy')
    p.add_argument("--monthly-rent", type=float, default=2400, help='Monthly rent')
    p.add_argument("--price", type=float, default=340000, help='Property price')
    p.add_argument("--expense-percent", type=float, default=28, help='Expenses percent of rent')
    p.add_argument("--vacancy-percent", type=float, default=5, help='Vacancy percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
