#!/usr/bin/env python3
# currency_conversion_fee.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 currency_conversion_fee.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Converted amount after exchange rate and fee.

Usage: python3 currency_conversion_fee.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    gross=a.amount*a.rate; fee=gross*a.fee_percent/100
    return f"gross_converted: {gross:.2f}\nfee: {fee:.2f}\nnet_received: {gross-fee:.2f}\neffective_rate: {(gross-fee)/a.amount:.4f}"


def main():
    p = argparse.ArgumentParser(description='Converted amount after exchange rate and fee')
    p.add_argument("--amount", type=float, default=1000, help='Amount to convert')
    p.add_argument("--rate", type=float, default=0.92, help='Exchange rate received per unit')
    p.add_argument("--fee-percent", type=float, default=2.5, help='Fee percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
