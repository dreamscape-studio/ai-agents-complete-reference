#!/usr/bin/env python3
"""Track refund claims CSV and flag overdue promised dates.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,csv,sys
from datetime import date
def main():
    p=argparse.ArgumentParser(description="Flag overdue refunds from CSV (merchant,order,amount,promised,received)")
    p.add_argument("file"); p.add_argument("--today",default=date.today().isoformat()); a=p.parse_args()
    today=date.fromisoformat(a.today); overdue=0
    for row in csv.DictReader(open(a.file,encoding="utf-8")):
        if row.get("received","").strip(): print(f"RECEIVED {row['merchant']} {row['amount']}"); continue
        days=(today-date.fromisoformat(row["promised"])).days
        print(f"{'OVERDUE '+str(days)+'d' if days>0 else 'waiting'} {row['merchant']} order {row['order']} amount {row['amount']}")
        overdue+=days>0
    return 1 if overdue else 0
if __name__=="__main__": sys.exit(main())
