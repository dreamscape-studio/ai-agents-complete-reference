#!/usr/bin/env python3
# loan_payment_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 loan_payment_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Monthly payment and total interest for a fixed-rate loan.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    months = int(round(a.years * 12))
    monthly_rate = a.rate / 100 / 12
    if monthly_rate == 0:
        payment = a.principal / months
    else:
        payment = a.principal * monthly_rate / (1 - (1 + monthly_rate) ** -months)
    total = payment * months
    return ("monthly_payment: %.2f\nmonths: %d\ntotal_paid: %.2f\ntotal_interest: %.2f"
            % (payment, months, total, total - a.principal))

def main():
    p = argparse.ArgumentParser(description='Monthly payment and total interest for a fixed-rate loan.')
    p.add_argument("--principal", type=float, required=True, help="Loan amount")
    p.add_argument("--rate", type=float, required=True, help="Annual rate percent")
    p.add_argument("--years", type=float, required=True, help="Loan term in years")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
