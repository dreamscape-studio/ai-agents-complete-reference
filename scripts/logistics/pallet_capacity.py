#!/usr/bin/env python3
# pallet_capacity.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 pallet_capacity.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Cartons per pallet layer and per pallet.

Usage: python3 pallet_capacity.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    per_layer=int(a.pallet_l//a.carton_l)*int(a.pallet_w//a.carton_w)
    rotated=int(a.pallet_l//a.carton_w)*int(a.pallet_w//a.carton_l)
    best=max(per_layer,rotated)
    return f"cartons_per_layer_best_orientation: {best}\nlayers: {a.layers}\ncartons_per_pallet: {best*a.layers}"


def main():
    p = argparse.ArgumentParser(description='Cartons per pallet layer and per pallet')
    p.add_argument("--pallet-l", type=float, default=120, help='Pallet length cm')
    p.add_argument("--pallet-w", type=float, default=100, help='Pallet width cm')
    p.add_argument("--carton-l", type=float, default=40, help='Carton length cm')
    p.add_argument("--carton-w", type=float, default=30, help='Carton width cm')
    p.add_argument("--layers", type=int, default=5, help='Layers stacked')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
