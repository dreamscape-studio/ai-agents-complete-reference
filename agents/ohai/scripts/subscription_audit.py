#!/usr/bin/env python3
"""Total subscriptions and flag renewals. Lines: name,monthly_cost,renewal_day,users
Example: printf "Music,11,5,2\nVideo,15,20,0\n" | subscription_audit.py
"""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); a=p.parse_args(); total=0.0; rows=[]
    for line in sys.stdin:
        if line.strip():
            name,cost,day,users=line.strip().split(","); cost=float(cost); total+=cost
            rows.append((name.strip(),cost,int(day),int(users)))
    for name,cost,day,users in sorted(rows,key=lambda r:-r[1]):
        flag="  <-- nobody uses it: cancel before renewal" if users==0 else ""
        print(f"{name}: {cost:.2f}/month, renews day {day}, users {users}{flag}")
    print(f"Total {total:.2f}/month, {total*12:.2f}/year")
if __name__=="__main__": main()
