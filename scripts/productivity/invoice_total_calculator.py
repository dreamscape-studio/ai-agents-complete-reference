#!/usr/bin/env python3
# invoice_total_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 invoice_total_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Invoice totals from an item,quantity,price CSV with optional tax rate.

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

def read_input(args):
    if getattr(args, "input", None) and args.input != "-":
        return Path(args.input).read_text(encoding="utf-8-sig", errors="replace")
    return sys.stdin.read()

import csv, io
def rows_to_csv(rows, fields, delimiter=","):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=fields, delimiter=delimiter, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k, "") for k in fields})
    return buf.getvalue()
def require_column(fields, name):
    if name not in fields:
        raise SystemExit("error: column not found: %r (have: %s)" % (name, ", ".join(fields)))

def transform(rows, fields, a):
    for col in ("item", "quantity", "price"):
        require_column(fields, col)
    lines, subtotal = [], 0.0
    for r in rows:
        qty, price = float(r["quantity"]), float(r["price"])
        amount = qty * price
        subtotal += amount
        lines.append("%-24s %6g x %8.2f = %10.2f" % (r["item"], qty, price, amount))
    tax = subtotal * a.tax_rate / 100.0
    lines.append("subtotal: %.2f" % subtotal)
    lines.append("tax (%.2f%%): %.2f" % (a.tax_rate, tax))
    lines.append("total: %.2f" % (subtotal + tax))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Invoice totals from an item,quantity,price CSV with optional tax rate.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--tax-rate", type=float, default=0.0, help="Tax rate percent (default 0)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    reader = csv.DictReader(io.StringIO(read_input(a)))
    rows = list(reader)
    fields = reader.fieldnames or []
    emit(a, transform(rows, fields, a))

if __name__ == "__main__":
    main()
