#!/usr/bin/env python3
"""List connections whose last audit is older than N days (CSV: name,last_checked).

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, csv, datetime, sys
def main():
    p=argparse.ArgumentParser(description="List overdue connection audits")
    p.add_argument("csv_file"); p.add_argument("--days",type=int,default=90); p.add_argument("--today",default=None); a=p.parse_args()
    today=datetime.date.fromisoformat(a.today) if a.today else datetime.date.today(); due=[]
    for r in csv.DictReader(open(a.csv_file,encoding="utf-8")):
        age=(today-datetime.date.fromisoformat(r["last_checked"])).days
        if age>a.days: due.append((r["name"],age))
    for name,age in due: print(f"{name}: {age} days since audit")
    print(f"{len(due)} overdue")
    return 1 if due else 0
if __name__=="__main__": sys.exit(main())
