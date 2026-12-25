#!/usr/bin/env python3
# seed_data_csv_generator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 seed_data_csv_generator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate deterministic sample CSV data (invented names/products) with a seed.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import csv, io, random

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

FIRST = ["Amal", "Basil", "Carmen", "Dario", "Elif", "Farid", "Greta", "Hassan", "Ines", "Jonas"]
LAST = ["Adeyemi", "Brown", "Costa", "Dubois", "Elmi", "Fischer", "Garcia", "Haddad", "Iversen", "Johnson"]
PRODUCTS = ["notebook", "mug", "backpack", "lamp", "keyboard", "bottle", "chair", "poster"]
CITIES = ["Cairo", "Lisbon", "Nairobi", "Oslo", "Porto", "Riga", "Sofia", "Tunis"]
def run(a):
    rng = random.Random(a.seed)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "name", "city", "product", "quantity", "price"])
    for i in range(1, max(a.rows, 0) + 1):
        w.writerow([i, rng.choice(FIRST) + " " + rng.choice(LAST), rng.choice(CITIES),
                    rng.choice(PRODUCTS), rng.randint(1, 20), "%.2f" % rng.uniform(2, 200)])
    return buf.getvalue()

def main():
    p = argparse.ArgumentParser(description='Generate deterministic sample CSV data (invented names/products) with a seed.')
    p.add_argument("--rows", type=int, default=10, help="Rows to generate (default 10)")
    p.add_argument("--seed", type=int, default=42, help="Random seed (default 42)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
