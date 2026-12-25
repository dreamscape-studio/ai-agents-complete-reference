#!/usr/bin/env python3
"""Show task load per person and suggest moves from the busiest. Lines: owner,task,minutes
Example: printf "Alex,forms,60\nSam,bins,10\n" | task_load_balancer.py
"""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); a=p.parse_args(); load={}; tasks={}
    for line in sys.stdin:
        if line.strip():
            owner,task,mins=[x.strip() for x in line.strip().split(",")]
            load[owner]=load.get(owner,0)+int(mins); tasks.setdefault(owner,[]).append((task,int(mins)))
    if not load: sys.exit("no tasks given")
    avg=sum(load.values())/len(load)
    for owner in sorted(load,key=lambda o:-load[o]): print(f"{owner}: {load[owner]}m (average {avg:.0f}m)")
    busiest=max(load,key=load.get); lightest=min(load,key=load.get)
    if busiest!=lightest and load[busiest]>avg:
        movable=sorted(tasks[busiest],key=lambda t:t[1])
        print(f"Suggestion: move '{movable[0][0]}' ({movable[0][1]}m) from {busiest} to {lightest}")
if __name__=="__main__": main()
