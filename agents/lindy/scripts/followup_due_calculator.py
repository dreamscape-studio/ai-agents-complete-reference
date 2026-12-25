#!/usr/bin/env python3
"""Compute follow-up chase dates from a start date and cadence in days."""
import argparse,datetime
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--start",required=True,help="YYYY-MM-DD")
    p.add_argument("--cadence",default="2,5,10",help="comma-separated day offsets")
    p.add_argument("--skip-weekends",action="store_true")
    a=p.parse_args(); start=datetime.date.fromisoformat(a.start)
    for off in a.cadence.split(","):
        d=start+datetime.timedelta(days=int(off))
        if a.skip_weekends:
            while d.weekday()>=5: d+=datetime.timedelta(days=1)
        print(f"+{off}d -> {d.isoformat()} ({d.strftime('%A')})")
    print("Stop the cadence on any reply, refusal, or resolution.")
    return 0
if __name__=="__main__": raise SystemExit(main())
