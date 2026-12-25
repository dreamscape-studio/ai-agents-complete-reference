#!/usr/bin/env python3
"""Check routine run times (HH:MM list) against quiet hours, e.g. 22:00-07:00."""
import argparse
def mins(t): h,m=t.split(":"); return int(h)*60+int(m)
def in_quiet(t,start,end):
    return start<=t<end if start<end else t>=start or t<end
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--times",required=True,help="comma-separated HH:MM run times")
    p.add_argument("--quiet",default="22:00-07:00")
    a=p.parse_args(); qs,qe=[mins(x) for x in a.quiet.split("-")]; bad=0
    for t in a.times.split(","):
        hit=in_quiet(mins(t.strip()),qs,qe); bad+=hit
        print(t.strip(),"INSIDE quiet hours" if hit else "ok")
    return 1 if bad else 0
if __name__=="__main__": raise SystemExit(main())
