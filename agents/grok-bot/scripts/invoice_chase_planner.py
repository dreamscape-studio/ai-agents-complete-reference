"""Plan invoice chases from CSV: invoice,client,amount,due,paid. Drafts only; sends nothing."""
import argparse, csv, sys
from datetime import date
def main():
    p=argparse.ArgumentParser(description="List overdue unpaid invoices with a draft chase line each.")
    p.add_argument("csv_file"); p.add_argument("--today",default=date.today().isoformat())
    p.add_argument("--min-days-overdue",type=int,default=1)
    a=p.parse_args(); today=date.fromisoformat(a.today)
    for r in csv.DictReader(open(a.csv_file,newline="",encoding="utf-8")):
        if r["paid"].strip().lower() in ("yes","y","true","1"): continue
        overdue=(today-date.fromisoformat(r["due"].strip())).days
        if overdue>=a.min_days_overdue:
            print(f"{r['invoice']} {r['client']}: {r['amount']} due {r['due']} ({overdue}d overdue)")
            print(f"  DRAFT: Hi {r['client']}, invoice {r['invoice']} for {r['amount']} was due {r['due']}. Could you confirm payment timing?")
    print("Drafts only: approve each message before any Bot sends it.")
    return 0
if __name__=="__main__": sys.exit(main())
