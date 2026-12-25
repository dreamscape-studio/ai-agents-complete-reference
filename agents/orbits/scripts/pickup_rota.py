#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Assign pickup drivers and backups across weekdays."""
import argparse
def main():
    p=argparse.ArgumentParser(description="Pickup rota with backups")
    p.add_argument("--drivers",default="Alex,Sam,Jordan")
    p.add_argument("--days",default="Mon,Tue,Wed,Thu,Fri")
    a=p.parse_args(); drivers=a.drivers.split(",")
    for i,day in enumerate(a.days.split(",")):
        print(f"{day}: driver {drivers[i%len(drivers)]}, backup {drivers[(i+1)%len(drivers)]}")
if __name__=="__main__": main()
