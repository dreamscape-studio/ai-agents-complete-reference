#!/usr/bin/env python3
"""Balance chores by minutes across adults and rotate hated jobs weekly.
Example: chore_rota.py --people Alex,Sam --chores "bins:20" "bathroom:45" "forms:30" --weeks 4
"""
import argparse
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--people",required=True); p.add_argument("--chores",nargs="+",required=True)
    p.add_argument("--weeks",type=int,default=4)
    a=p.parse_args(); people=[x.strip() for x in a.people.split(",")]
    chores=[]
    for c in a.chores:
        n,_,m=c.partition(":"); chores.append((n.strip(),int(m or 0)))
    chores.sort(key=lambda x:-x[1])
    for week in range(a.weeks):
        totals={person:0 for person in people}; assign={person:[] for person in people}
        rotated=chores[week%len(chores):]+chores[:week%len(chores)] if chores else []
        for name,mins in sorted(rotated,key=lambda x:-x[1]):
            person=min(people,key=lambda x:totals[x]); assign[person].append(f"{name} ({mins}m)"); totals[person]+=mins
        print(f"Week {week+1}:")
        for person in people: print(f"  {person}: {totals[person]}m - {', '.join(assign[person])}")
if __name__=="__main__": main()
