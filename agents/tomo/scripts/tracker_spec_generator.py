#!/usr/bin/env python3
"""Generate a tracker field spec from a goal type. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    specs={'workout':['date','exercise','sets','effort','done'],'savings':['date','deposit','balance','target'],'habit':['date','done','streak','note'],'meal':['date','meal','calories','protein'],'budget':['date','category','planned','actual']}
    return 'fields: '+', '.join(specs.get(x.strip().lower(),['date','value','note']))

def main():
    parser=argparse.ArgumentParser(description="Generate a tracker field spec from a goal type. Input: goal type: workout, savings, habit, meal, or budget.")
    parser.add_argument("input", help="goal type: workout, savings, habit, meal, or budget")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
