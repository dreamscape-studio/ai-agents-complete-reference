#!/usr/bin/env python3
"""Fair carpool rotation across families for a term.
Example: carpool_matrix.py --families Alex,Sam,Jo --weeks 12 --seats 4 --children 3
"""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--families",required=True)
    p.add_argument("--weeks",type=int,default=10); p.add_argument("--seats",type=int,default=4)
    p.add_argument("--children",type=int,default=3); a=p.parse_args()
    fams=[x.strip() for x in a.families.split(",")]
    if a.children>a.seats: sys.exit("not enough seats for the children in one car")
    counts={f:0 for f in fams}
    for week in range(1,a.weeks+1):
        driver=min(fams,key=lambda f:counts[f]); counts[driver]+=1
        print(f"Week {week}: {driver} drives ({a.children} children, {a.seats} seats) - confirm the day before")
    print("Totals:",counts)
if __name__=="__main__": main()
