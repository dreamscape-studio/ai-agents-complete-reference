#!/usr/bin/env python3
"""Build a five-line morning brief from supplied fields. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def brief(weather,event,priority):return '\n'.join([f'Weather: {weather}',f'First event: {event}',f'Priority: {priority}'])
def main():
    p=argparse.ArgumentParser(description='Morning brief builder');p.add_argument('--weather',required=True);p.add_argument('--event',required=True);p.add_argument('--priority',required=True)
    a=p.parse_args();print(brief(a.weather,a.event,a.priority))
if __name__=='__main__':main()
