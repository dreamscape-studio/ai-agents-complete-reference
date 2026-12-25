#!/usr/bin/env python3
# json_pretty.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 json_pretty.py FILE.json [--sort-keys]
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, json, sys
def main():
    p=argparse.ArgumentParser(description="Pretty-print JSON and validate it.")
    p.add_argument("file"); p.add_argument("--sort-keys",action="store_true"); a=p.parse_args()
    try: data=json.load(open(a.file,encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"Invalid JSON: {e}",file=sys.stderr); sys.exit(1)
    json.dump(data,sys.stdout,ensure_ascii=False,indent=2,sort_keys=a.sort_keys); print()
if __name__=="__main__": main()
