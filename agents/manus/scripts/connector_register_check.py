#!/usr/bin/env python3
# Check CSV connector register: service,scope,revocation,last_reviewed (YYYY-MM-DD)
import argparse,csv,io
from datetime import date
DEMO="service,scope,revocation,last_reviewed\nDrive,read-only,account settings > revoke,2026-12-01\nSlack,write,,2026-06-01\n"
def main():
    p=argparse.ArgumentParser(description="Flag connectors missing revocation paths or overdue for review.")
    p.add_argument("csvfile",nargs="?",help="CSV register (demo data if omitted)")
    p.add_argument("--today",default="2026-12-25",help="reference date YYYY-MM-DD")
    p.add_argument("--max-age-days",type=int,default=90)
    a=p.parse_args()
    today=date.fromisoformat(a.today)
    text=open(a.csvfile,encoding="utf-8").read() if a.csvfile else DEMO
    for r in csv.DictReader(io.StringIO(text)):
        issues=[]
        if not (r.get("revocation") or "").strip(): issues.append("no revocation path recorded")
        try:
            age=(today-date.fromisoformat(r["last_reviewed"].strip())).days
            if age>a.max_age_days: issues.append(f"review {age} days old")
        except Exception: issues.append("last_reviewed missing or invalid")
        print(f"{r.get('service','?')} ({r.get('scope','?')}): {'; '.join(issues) if issues else 'OK'}")
if __name__=="__main__": main()
