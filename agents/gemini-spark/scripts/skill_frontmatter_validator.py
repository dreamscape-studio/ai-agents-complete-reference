#!/usr/bin/env python3
"""Validate a SKILL.md has a title and Purpose section. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse
def main():
 p=argparse.ArgumentParser(description='Validate SKILL.md basics');p.add_argument('file');a=p.parse_args()
 t=open(a.file).read()
 print('title','OK' if t.lstrip().startswith('# ') else 'MISSING')
 print('purpose','OK' if '## Purpose' in t else 'MISSING')
 print('boundary','OK' if any(w in t.lower() for w in ['approve','confirm','ask']) else 'MISSING')
if __name__=='__main__': main()
