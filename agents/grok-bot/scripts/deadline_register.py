"""List upcoming deadlines from CSV: item,date,owner,source."""
import argparse, csv, sys
from datetime import date, timedelta
def main():
    p=argparse.ArgumentParser(description="Show deadlines due within a window, soonest first.")
    p.add_argument("csv_file"); p.add_argument("--days",type=int,default=30)
    p.add_argument("--today",default=date.today().isoformat())
    a=p.parse_args(); today=date.fromisoformat(a.today); rows=[]
    for r in csv.DictReader(open(a.csv_file,newline="",encoding="utf-8")):
        d=date.fromisoformat(r["date"].strip()); rows.append((d,r))
    for d,r in sorted(rows):
        delta=(d-today).days
        if delta<0: print(f"OVERDUE {-delta}d  {r['item']} (owner {r['owner']}, source {r['source']})")
        elif delta<=a.days: print(f"in {delta:3d}d     {r['item']} (owner {r['owner']}, source {r['source']})")
    return 0
if __name__=="__main__": sys.exit(main())
