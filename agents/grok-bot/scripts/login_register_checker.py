"""Check a CSV login register: account,why,bots,revoke,last_checked (YYYY-MM-DD)."""
import argparse, csv, sys
from datetime import date
def main():
    p=argparse.ArgumentParser(description="Flag stale or incomplete entries in a shared-login register.")
    p.add_argument("csv_file"); p.add_argument("--max-age-days",type=int,default=90)
    p.add_argument("--today",default=date.today().isoformat(),help="override today (YYYY-MM-DD) for testing")
    a=p.parse_args(); today=date.fromisoformat(a.today); bad=0
    for r in csv.DictReader(open(a.csv_file,newline="",encoding="utf-8")):
        issues=[]
        for f in ("account","why","bots","revoke","last_checked"):
            if not (r.get(f) or "").strip(): issues.append(f"missing {f}")
        if r.get("last_checked"):
            try:
                age=(today-date.fromisoformat(r["last_checked"].strip())).days
                if age>a.max_age_days: issues.append(f"checked {age} days ago")
            except ValueError: issues.append("bad last_checked date")
        if issues: bad+=1; print(f"{r.get('account','?')}: {'; '.join(issues)}")
    print(f"{bad} entr{'y' if bad==1 else 'ies'} need attention.")
    return 1 if bad else 0
if __name__=="__main__": sys.exit(main())
