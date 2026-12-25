#!/usr/bin/env python3
# Audit CSV automations: name,owner,last_useful_output,credits_period
import argparse,csv,io
from datetime import date
DEMO="name,owner,last_useful_output,credits_period\ncompetitor watch,Alex,2026-12-20,300\nold price scraper,,2026-09-01,1200\n"
def main():
    p=argparse.ArgumentParser(description="Recommend keep/fix/kill per automation from last useful output.")
    p.add_argument("csvfile",nargs="?",help="CSV register (demo data if omitted)")
    p.add_argument("--today",default="2026-12-25")
    p.add_argument("--stale-days",type=int,default=45)
    a=p.parse_args()
    today=date.fromisoformat(a.today)
    text=open(a.csvfile,encoding="utf-8").read() if a.csvfile else DEMO
    for r in csv.DictReader(io.StringIO(text)):
        age=(today-date.fromisoformat(r["last_useful_output"].strip())).days
        verdict="KILL candidate" if age>a.stale_days else "keep"
        if not (r.get("owner") or "").strip(): verdict+=" (no owner - assign or kill)"
        print(f"{r['name']}: last useful {age} days ago, {r['credits_period']} credits/period -> {verdict}")
if __name__=="__main__": main()
