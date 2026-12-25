#!/usr/bin/env python3
"""Track permission slips: signed, fee, packed, returned. Lines: child,activity,deadline,signed,fee_paid,packed,returned (yes/no)
Example: printf "Mia,zoo,2026-02-01,yes,no,no,no\n" | permission_slip_tracker.py
"""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); a=p.parse_args(); open_count=0
    for line in sys.stdin:
        if not line.strip(): continue
        child,activity,deadline,signed,fee,packed,returned=[x.strip() for x in line.strip().split(",")]
        todo=[label for label,val in [("sign",signed),("pay fee",fee),("pack kit",packed),("return slip",returned)] if val.lower()!="yes"]
        if todo: open_count+=1; print(f"{child} / {activity} by {deadline}: still to {', '.join(todo)}")
        else: print(f"{child} / {activity}: complete")
    print(f"{open_count} slip(s) still open")
if __name__=="__main__": main()
