#!/usr/bin/env python3
# fertilizer_npk_amount.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 fertilizer_npk_amount.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Fertilizer product needed to supply a nutrient target.

Usage: python3 fertilizer_npk_amount.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    per_ha=a.nutrient_kg_per_ha/(a.product_percent/100)
    return f"product_kg_per_ha: {per_ha:.1f}\ntotal_product_kg: {per_ha*a.hectares:.0f}\nbags_50kg: {per_ha*a.hectares/50:.1f}"


def main():
    p = argparse.ArgumentParser(description='Fertilizer product needed to supply a nutrient target')
    p.add_argument("--hectares", type=float, default=10, help='Hectares')
    p.add_argument("--nutrient-kg-per-ha", type=float, default=120, help='Nutrient needed kg per ha')
    p.add_argument("--product-percent", type=float, default=46, help='Nutrient percent in product')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
