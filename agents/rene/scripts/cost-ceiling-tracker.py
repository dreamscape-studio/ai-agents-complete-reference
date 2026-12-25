#!/usr/bin/env python3
"""Total plan+credits+purchases CSV against a monthly ceiling.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,csv
p=argparse.ArgumentParser(description="Monthly cost vs ceiling from CSV: item,amount")
p.add_argument("csvfile"); p.add_argument("--ceiling",type=float,required=True)
a=p.parse_args(); total=0.0
for r in csv.DictReader(open(a.csvfile,newline="")):
    total+=float(r["amount"]); print(f"{r['item']}: {float(r['amount']):.2f}")
print(f"TOTAL {total:.2f} / ceiling {a.ceiling:.2f} -> {'OVER' if total>a.ceiling else 'within'}")
print("Verify current Rene pricing at checkout; published pricing is NOT VERIFIED.")
