"""Flag old allow-always grants from CSV: grant,given,context."""
import argparse, csv, sys
from datetime import date
def main():
    p=argparse.ArgumentParser(description="List standing grants older than a review age.")
    p.add_argument("csv_file"); p.add_argument("--max-age-days",type=int,default=30)
    p.add_argument("--today",default=date.today().isoformat())
    a=p.parse_args(); today=date.fromisoformat(a.today); flagged=0
    for r in csv.DictReader(open(a.csv_file,newline="",encoding="utf-8")):
        age=(today-date.fromisoformat(r["given"].strip())).days
        if age>a.max_age_days:
            flagged+=1; print(f"REVIEW ({age}d old) {r['grant']} - context: {r['context']}")
    print(f"{flagged} grant(s) due for review. Convert sends/spends back to allow once.")
    return 0
if __name__=="__main__": sys.exit(main())
