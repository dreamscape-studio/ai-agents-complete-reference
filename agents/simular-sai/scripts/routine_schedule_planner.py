#!/usr/bin/env python3
"""Print the next run dates for a Sai routine cadence.

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Print the next run dates for a Sai routine cadence.')
    p.add_argument('--cadence',choices=['daily','weekdays','weekly','monthly'],required=True); p.add_argument('--count',type=int,default=8); p.add_argument('--start',default=None)
    a = p.parse_args()
    import datetime as dt
    d=dt.date.fromisoformat(a.start) if a.start else dt.date.today(); out=[]
    while len(out)<a.count:
        ok={'daily':True,'weekdays':d.weekday()<5,'weekly':True,'monthly':True}[a.cadence]
        if ok: out.append(d)
        d+=dt.timedelta(days=7 if a.cadence=='weekly' else 30 if a.cadence=='monthly' else 1)
    print('\n'.join(str(x) for x in out))

if __name__ == "__main__":
    main()
