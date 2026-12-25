#!/usr/bin/env python3
"""Split shared expenses and show who owes whom. Lines: payer,amount,item
Example: printf "Alex,40,groceries\nSam,10,milk\n" | shared_expense_splitter.py --people Alex,Sam
"""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--people",required=True); a=p.parse_args()
    people=[x.strip() for x in a.people.split(",")]; paid={x:0.0 for x in people}
    for line in sys.stdin:
        if line.strip():
            payer,amt,*_=line.strip().split(","); paid[payer.strip()]=paid.get(payer.strip(),0)+float(amt)
    total=sum(paid.values()); share=total/len(people)
    print(f"Total {total:.2f}, fair share {share:.2f} each")
    for person in people:
        diff=paid[person]-share
        print(f"{person}: paid {paid[person]:.2f}, {'is owed' if diff>0 else 'owes'} {abs(diff):.2f}")
if __name__=="__main__": main()
